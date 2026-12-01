#!/usr/bin/env python3
"""Validate the Vertical Forge knowledge base (maintainer tool, not uploaded).

Checks:
  1. SKILL.md frontmatter (name format and folder match, description length), body length.
  2. No placeholder markers (TODO, TBD, FIXME, XXX, lorem ipsum) in upload files.
  3. Path references inside markdown resolve to files in the pack. References to
     files planned for a later checkpoint (src/planned-files.json) are warnings.
  4. DoD rule files (src/dod/*.json): schema, unique ids, enums, known auto types,
     trigger ids in applies_if exist; rendered markdown is up to date.
  5. Domain packs: metadata lines and the twelve numbered sections.
  6. Disclaimer present where the brief requires it.
  7. Compliance document templates carry the draft header.
  8. Law files (references/laws/**): metadata block (id, enums, JSON key_dates and
     applies_when with known triggers) and the eleven sections.
  9. Laws index (src/laws-index.json, references/laws/index.md, triggers.md) in sync
     with the law files (regenerate with tools/laws_index.py).

Usage: python3 tools/validate_kb.py [--pack DIR] [--strict]
  --strict  treat warnings as errors (use at packaging time).
Exit codes: 0 ok, 1 errors found, 2 usage error.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_common as kc  # noqa: E402

DOD_CATEGORIES = {"functional", "quality", "security", "privacy", "accessibility",
                  "i18n", "legal", "docs", "release", "ops"}
DOD_CHECK_TYPES = {"automated", "evidence", "manual"}
DOD_AUTO_TYPES = {"file_exists", "file_contains", "file_contains_all", "file_not_contains",
                  "sections_contain", "json_field", "state_gate", "glob_exists",
                  "glob_exists_all", "glob_contains", "glob_all_contain", "traceability",
                  "coverage"}
DOD_REQUIRED = {"id", "title", "level", "category", "check_type", "check", "pass_criterion"}
DISCLAIMER_RE = re.compile(r"not legal advice", re.IGNORECASE)
DISCLAIMER_FILES = ["skills/forge-start/SKILL.md", "skills/forge-compliance/SKILL.md",
                    "references/laws/README.md", "README.md"]
COMPLIANCE_TEMPLATES = ["dpia.md", "ropa.md", "privacy-policy.md", "cookie-notice.md",
                        "eula-tos.md", "accessibility-statement.md",
                        "accessibility-conformance-report.md", "ai-transparency-notice.md",
                        "security-policy-vdp.md", "incident-runbook.md",
                        "retention-schedule.md", "compliance-matrix.md"]
PACK_META = ["id:", "version:", "last_verified:", "jurisdictions_covered:", "scope_boundary:"]
LAW_META = ["id", "title", "citation", "jurisdiction", "type", "official_source", "status",
            "key_dates", "applies_when", "last_verified", "verified_by", "confidence"]
LAW_TYPES = {"regulation", "directive", "statute", "rule", "guidance", "standard"}
LAW_STATUSES = {"in force", "partially applicable", "adopted, not yet applicable",
                "proposal/amendment pending"}
LAW_CONFIDENCE = {"high", "medium", "low"}
LAW_VERIFIED_BY = ("web check against official source", "secondary source only")
LAW_SECTIONS = ["Plain-language summary", "Does it apply", "Key obligations",
                "Technical controls", "Evidence", "Documents required", "Deadlines",
                "Penalties", "Common mistakes", "Related instruments", "Sources"]


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, where, msg):
        self.errors.append(f"ERROR {where}: {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"WARN  {where}: {msg}")


def check_skills(pack, rep):
    skills = sorted(pack.glob("skills/*/SKILL.md"))
    if not skills:
        rep.err("skills", "no SKILL.md found")
    for s in skills:
        where = kc.rel(s, pack)
        fm, body = kc.parse_frontmatter(kc.read(s))
        if fm is None:
            rep.err(where, "missing frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not kc.NAME_RE.match(name) or len(name) > 64:
            rep.err(where, f"invalid name '{name}'")
        if name != s.parent.name:
            rep.err(where, f"name '{name}' does not match folder '{s.parent.name}'")
        if not 1 <= len(desc) <= 1024:
            rep.err(where, f"description length {len(desc)} outside 1..1024")
        extra = set(fm) - {"name", "description", "license", "compatibility", "metadata",
                           "allowed-tools"}
        if extra:
            rep.err(where, f"non-standard frontmatter fields {sorted(extra)}")
        lines = body.count("\n") + 1
        if lines > 500:
            rep.err(where, f"body has {lines} lines (> 500)")


def check_placeholders(pack, rep):
    for f in kc.pack_files(pack):
        if f.suffix not in kc.TEXT_EXT:
            continue
        for n, line in enumerate(kc.read(f).splitlines(), 1):
            if kc.PLACEHOLDER_RE.search(line):
                rep.err(f"{kc.rel(f, pack)}:{n}", "placeholder marker")


def check_refs(pack, rep):
    planned = kc.planned_files()
    for f in kc.pack_files(pack):
        if f.suffix != ".md":
            continue
        for ref in set(kc.path_refs(kc.read(f))):
            target = pack / ref
            if target.exists():
                continue
            key = ref.rstrip("/")
            if key in planned or key + "/" in planned or any(key.startswith(p.rstrip("/") + "/") for p in planned
                                     if p.endswith("/")):
                rep.warn(kc.rel(f, pack), f"reference to planned file {ref} "
                                          f"({planned.get(key) or planned.get(key + '/', 'planned folder')})")
            else:
                rep.err(kc.rel(f, pack), f"broken reference {ref}")


def check_dod(rep):
    ids = set()
    triggers = kc.trigger_ids()
    for src in sorted((kc.SRC / "dod").glob("*.json")):
        where = f"src/dod/{src.name}"
        try:
            d = kc.load_json(src)
        except json.JSONDecodeError as e:
            rep.err(where, f"invalid JSON: {e}")
            continue
        for inc in d.get("includes", []):
            if not (kc.SRC / "dod" / f"{inc}.json").exists():
                rep.err(where, f"includes unknown level {inc}")
        for r in d.get("rules", []):
            rid = r.get("id", "?")
            missing = DOD_REQUIRED - set(r)
            if missing:
                rep.err(f"{where}:{rid}", f"missing fields {sorted(missing)}")
            if rid in ids:
                rep.err(f"{where}:{rid}", "duplicate id")
            ids.add(rid)
            if not re.match(r"^DOD-[A-Z]+-[A-Z0-9]+-\d{3}$", rid):
                rep.err(f"{where}:{rid}", "id format")
            if r.get("category") not in DOD_CATEGORIES:
                rep.err(f"{where}:{rid}", f"category {r.get('category')}")
            if r.get("check_type") not in DOD_CHECK_TYPES:
                rep.err(f"{where}:{rid}", f"check_type {r.get('check_type')}")
            if r.get("check_type") == "automated":
                auto = r.get("auto") or {}
                if auto.get("type") not in DOD_AUTO_TYPES:
                    rep.err(f"{where}:{rid}", f"automated rule without known auto type")
            for t in (r.get("applies_if") or {}).get("any_trigger", []):
                if t not in triggers:
                    rep.err(f"{where}:{rid}", f"unknown trigger {t}")
    render = kc.ROOT / "tools" / "render_dod.py"
    res = subprocess.run([sys.executable, str(render), "--check"], capture_output=True, text=True)
    if res.returncode != 0:
        rep.err("references/dod", res.stdout.strip() or res.stderr.strip())


def check_domain_packs(pack, rep):
    for f in sorted(pack.glob("references/domain-packs/*.md")):
        if f.name.startswith("_"):
            continue
        text, where = kc.read(f), kc.rel(f, pack)
        head = "\n".join(text.splitlines()[:8])
        for m in PACK_META:
            if m not in head:
                rep.err(where, f"missing metadata '{m}'")
        mdate = re.search(r"last_verified:\s*(\d{4}-\d{2}-\d{2})", head)
        if mdate:
            age = (date.today() - date.fromisoformat(mdate.group(1))).days
            if age > 90:
                rep.warn(where, f"last_verified {age} days ago")
        for n in range(1, 13):
            if not re.search(rf"(?m)^## {n}\. ", text):
                rep.err(where, f"missing section {n}")


def check_disclaimers(pack, rep):
    planned = kc.planned_files()
    for r in DISCLAIMER_FILES:
        p = pack / r
        if not p.exists():
            (rep.warn if r in planned else rep.err)(r, "file missing (disclaimer required)")
        elif not DISCLAIMER_RE.search(kc.read(p)):
            rep.err(r, "disclaimer ('not legal advice') missing")


def check_templates(pack, rep):
    for name in COMPLIANCE_TEMPLATES:
        p = pack / "templates" / name
        if not p.exists():
            rep.err(f"templates/{name}", "missing")
        elif "Draft generated by software" not in kc.read(p):
            rep.err(f"templates/{name}", "draft header missing")


def law_meta(head):
    """Return {key: raw value} for the law metadata lines in the file head."""
    meta = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep and key in LAW_META and key not in meta:
            meta[key] = value.strip()
    return meta


def check_law_meta(meta, f, pack, rep, triggers):
    where = kc.rel(f, pack)
    top = Path(kc.rel(f, pack / "references" / "laws")).parts[0]
    if meta.get("id") and meta["id"] != f"{top}-{f.stem}":
        rep.err(where, f"id '{meta['id']}' should be '{top}-{f.stem}'")
    for key, allowed in (("type", LAW_TYPES), ("status", LAW_STATUSES)):
        if key in meta:
            bad = [p for p in meta[key].split("; ") if p not in allowed]
            if bad:
                rep.err(where, f"{key} value(s) {bad} not in {sorted(allowed)}")
    if meta.get("confidence") and meta["confidence"] not in LAW_CONFIDENCE:
        rep.err(where, f"confidence '{meta['confidence']}'")
    if meta.get("verified_by") and not meta["verified_by"].startswith(LAW_VERIFIED_BY):
        rep.err(where, "verified_by must start with one of " + " | ".join(LAW_VERIFIED_BY))
    if meta.get("official_source") and not meta["official_source"].startswith("https://"):
        rep.err(where, "official_source must be an https URL")
    if "key_dates" in meta:
        try:
            dates = json.loads(meta["key_dates"])
            assert isinstance(dates, list) and dates
            for d in dates:
                assert set(d) == {"date", "what"} and d["what"]
                date.fromisoformat(d["date"])
        except (ValueError, AssertionError, TypeError, AttributeError):
            rep.err(where, 'key_dates must be a JSON list of {"date": "YYYY-MM-DD", "what": "..."}')
    if "applies_when" in meta:
        try:
            rule = json.loads(meta["applies_when"])
            assert isinstance(rule, dict) and rule and set(rule) <= {"any", "all", "none"}
            assert rule.get("any") or rule.get("all")
            for ids in rule.values():
                for t in ids:
                    if t not in triggers:
                        rep.err(where, f"applies_when: unknown trigger '{t}'")
        except (ValueError, AssertionError, TypeError, AttributeError):
            rep.err(where, 'applies_when must be JSON {"any": [...], "all": [...], "none": [...]}')


def check_laws(pack, rep):
    triggers = kc.trigger_ids()
    for f in sorted(pack.glob("references/laws/**/*.md")):
        if f.parent == pack / "references" / "laws":
            continue  # README, index, triggers
        text, where = kc.read(f), kc.rel(f, pack)
        head = text.split("\n## ", 1)[0]
        if not text.startswith("# ") or "```text\nid:" not in head:
            rep.err(where, "must start with '# Title' and a ```text metadata block beginning with 'id:'")
        for key in LAW_META:
            if not re.search(rf"(?m)^{key}:", head):
                rep.err(where, f"missing metadata '{key}'")
        check_law_meta(law_meta(head), f, pack, rep, triggers)
        lv = re.search(r"(?m)^last_verified:\s*(\d{4}-\d{2}-\d{2})", head)
        if lv:
            age = (date.today() - date.fromisoformat(lv.group(1))).days
            if age > 30:
                rep.warn(where, f"last_verified {age} days ago (packaging needs <= 30)")
        if re.search(r"(?m)^confidence:\s*low", head) and "UNVERIFIED" not in text:
            rep.warn(where, "confidence low but no UNVERIFIED marker")
        for s in LAW_SECTIONS:
            if not re.search(rf"(?m)^##\s+\d+\.\s+{re.escape(s)}", text):
                rep.err(where, f"missing section '{s}'")


def check_index(pack, rep):
    """The generated laws index and views must match the law files."""
    if pack != kc.PACK:
        return
    import laws_index
    for path, content in laws_index.outputs(pack).items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            rep.err(str(path.relative_to(kc.ROOT)), "out of date: run python3 tools/laws_index.py")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, default=kc.PACK, help="pack root (default: pack/vertical-forge)")
    ap.add_argument("--strict", action="store_true", help="warnings count as errors")
    args = ap.parse_args()
    pack = args.pack.resolve()
    if not (pack / "README.md").exists():
        print(f"not a pack root: {pack}", file=sys.stderr)
        return 2
    rep = Report()
    check_skills(pack, rep)
    check_placeholders(pack, rep)
    check_refs(pack, rep)
    check_dod(rep)
    check_domain_packs(pack, rep)
    check_disclaimers(pack, rep)
    check_templates(pack, rep)
    check_laws(pack, rep)
    check_index(pack, rep)
    for line in rep.errors + rep.warnings:
        print(line)
    print(f"\nvalidate_kb: {len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")
    failed = rep.errors or (args.strict and rep.warnings)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
