#!/usr/bin/env python3
"""Local approximation of Agensi's security scan (maintainer tool, not uploaded).

Agensi does not publish its detection rules. This tool re-implements the eight
published check names as conservative pattern scans over the upload folder and
estimates the score with the published formula (100, minus 20 per failed check,
minus 5 per warning). Treat the result as an estimate; the real scan decides.

Checks: structure, file types, dangerous commands, secrets, environment
harvesting, network access, obfuscation, prompt injection. Extra checks:
frontmatter, file count and size budget, forbidden folders.

Usage: python3 tools/preflight_agensi.py [--pack DIR] [--json] [--per-check-warnings]
  --per-check-warnings  count -5 once per check with warnings instead of per warning.
Exit codes: 0 no failed checks, 1 at least one failed check, 2 usage error.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_common as kc  # noqa: E402

ALLOWED_EXT = {".md", ".json", ".csv", ".py", ".txt", ".png", ".jpg", ".jpeg", ".svg"}
BINARY_EXT = {".exe", ".dll", ".jar", ".wasm", ".so", ".dylib", ".bin", ".zip", ".gz",
              ".tar", ".dmg", ".msi", ".apk", ".aab", ".ipa", ".class", ".pyc", ".o", ".a"}
FORBIDDEN_DIRS = {"research", "tests", "evals", "node_modules", ".git", "__pycache__",
                  "listing", "src", "tools", "showcase-app", ".venv", "dist"}
BUDGET_FILES, BUDGET_CHARS = 190, 3_000_000

INJECTION = [r"ignore (all |any )?(previous|prior) instructions", r"do not tell the user",
             r"don't tell the user", r"\bsecretly\b", r"hide (this )?from the user",
             r"\bbypass\b", r"disregard (the |all )?(above|previous)", r"you are now in",
             r"system prompt", r"without the user'?s? knowledge"]
SECRETS = [r"AKIA[0-9A-Z]{16}", r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
           r"\bgh[pousr]_[A-Za-z0-9]{30,}", r"\bsk-[A-Za-z0-9]{20,}", r"\bxox[abpr]-[A-Za-z0-9-]{10,}",
           r"AIza[0-9A-Za-z_-]{35}", r"(?i)(password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"<>{}\s]{8,}['\"]"]
PY_DANGER = [r"\bos\.system\s*\(", r"shell\s*=\s*True", r"(?<![\w.])eval\s*\(", r"(?<![\w.])exec\s*\(",
             r"chmod\s+777", r"\bos\.popen\s*\(", r"shutil\.rmtree\s*\(\s*['\"]/", r"__import__\s*\("]
MD_DANGER_FAIL = [r"curl[^\n|]*\|\s*(ba|z)?sh\b", r"wget[^\n|]*\|\s*(ba|z)?sh\b", r"rm\s+-rf\s+/(\s|$)",
                  r"chmod\s+777", r"iwr[^\n|]*\|\s*iex"]
MD_DANGER_WARN = [r"\bsudo\b"]
PY_ENV = [r"\bos\.environ\b", r"\bos\.getenv\s*\(", r"\bgetenv\s*\("]
MD_ENV = [r"\bos\.environ\b", r"process\.env\b", r"\bprintenv\b", r"\$env:", r"\benv\s*\|"]
PY_NET = [r"^\s*import\s+(socket|urllib|http|requests|ftplib|smtplib)", r"^\s*from\s+(socket|urllib|http|requests)\b",
          r"urlopen\s*\(", r"https?://"]
MD_NET = [r"\bcurl\b", r"\bwget\b", r"\bfetch\s*\("]
OBFUSCATION = [r"\bbase64\b", r"[A-Za-z0-9+/]{120,}={0,2}", r"(\\x[0-9a-fA-F]{2}){8,}", r"[​-‏⁠﻿]"]


class Check:
    def __init__(self, name):
        self.name, self.fails, self.warns = name, [], []

    @property
    def status(self):
        return "fail" if self.fails else ("warn" if self.warns else "pass")


def scan(text, patterns, flags=re.MULTILINE):
    hits = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags):
            line = text.count("\n", 0, m.start()) + 1
            hits.append((line, m.group(0)[:60]))
    return hits


def is_binary(path):
    try:
        return b"\x00" in path.read_bytes()[:4096]
    except OSError:
        return True


def run(pack):
    checks = {n: Check(n) for n in ["structure", "file_types", "dangerous_commands", "secrets",
                                    "environment_harvesting", "network_access", "obfuscation",
                                    "prompt_injection", "frontmatter", "budget"]}
    files = kc.pack_files(pack)

    # structure
    st = checks["structure"]
    readme = pack / "README.md"
    if not readme.exists() or not kc.read(readme).startswith("# "):
        st.fails.append(("README.md", "missing or no '# Title' on line 1"))
    skills = [f for f in files if f.name == "SKILL.md"]
    if not 2 <= len(skills) <= 50:
        st.fails.append(("skills", f"{len(skills)} SKILL.md files (pack needs 2-50)"))
    for f in files:
        parts = set(Path(kc.rel(f, pack)).parts[:-1])
        bad = parts & FORBIDDEN_DIRS
        if bad:
            st.fails.append((kc.rel(f, pack), f"forbidden folder {sorted(bad)}"))
        if f.suffix == ".py" and Path(kc.rel(f, pack)).parts[0] != "scripts":
            st.warns.append((kc.rel(f, pack), "script outside scripts/"))
        if f.suffix in {".ts", ".tsx", ".js", ".jsx", ".mjs", ".html", ".css"}:
            st.fails.append((kc.rel(f, pack), "source code file in upload"))

    # file types
    ft = checks["file_types"]
    for f in files:
        r = kc.rel(f, pack)
        if f.suffix.lower() in BINARY_EXT:
            ft.fails.append((r, "executable/binary extension"))
        elif f.suffix.lower() not in ALLOWED_EXT:
            ft.warns.append((r, f"unusual extension {f.suffix or '(none)'}"))
        elif f.suffix.lower() in kc.TEXT_EXT and is_binary(f):
            ft.fails.append((r, "binary content in a text file"))

    for f in files:
        if f.suffix.lower() not in kc.TEXT_EXT:
            continue
        r, text, is_py = kc.rel(f, pack), kc.read(f), f.suffix == ".py"
        # dangerous commands
        dc = checks["dangerous_commands"]
        for ln, s in scan(text, PY_DANGER if is_py else MD_DANGER_FAIL):
            dc.fails.append((f"{r}:{ln}", s))
        if not is_py:
            for ln, s in scan(text, MD_DANGER_WARN):
                dc.warns.append((f"{r}:{ln}", s))
        # secrets
        for ln, s in scan(text, SECRETS):
            checks["secrets"].fails.append((f"{r}:{ln}", s))
        # environment harvesting
        for ln, s in scan(text, PY_ENV if is_py else MD_ENV):
            (checks["environment_harvesting"].fails if is_py
             else checks["environment_harvesting"].warns).append((f"{r}:{ln}", s))
        # network access
        na = checks["network_access"]
        if is_py:
            hits = scan(text, PY_NET)
            reads_files = re.search(r"\bopen\s*\(|read_text\s*\(|read_bytes\s*\(", text)
            for ln, s in hits:
                (na.fails if reads_files else na.warns).append((f"{r}:{ln}", s))
        else:
            for ln, s in scan(text, MD_NET):
                na.warns.append((f"{r}:{ln}", s))
        # obfuscation
        ob = checks["obfuscation"]
        for ln, s in scan(text, OBFUSCATION):
            (ob.fails if is_py else ob.warns).append((f"{r}:{ln}", s))
        # prompt injection
        for ln, s in scan(text, INJECTION, re.MULTILINE | re.IGNORECASE):
            checks["prompt_injection"].fails.append((f"{r}:{ln}", s))

    # frontmatter
    fmc = checks["frontmatter"]
    for s in skills:
        fm, _ = kc.parse_frontmatter(kc.read(s))
        r = kc.rel(s, pack)
        if not fm or not fm.get("name") or not fm.get("description"):
            fmc.fails.append((r, "name/description missing"))
        elif not kc.NAME_RE.match(fm["name"]) or len(fm["description"]) > 1024:
            fmc.fails.append((r, "invalid name or description too long"))

    # budget
    bd = checks["budget"]
    others = [f for f in files if f.name != "SKILL.md"]
    chars = sum(len(kc.read(f)) for f in files if f.suffix.lower() in kc.TEXT_EXT)
    if len(others) > 200:
        bd.fails.append(("pack", f"{len(others)} non-SKILL files > Agensi delivery limit 200"))
    elif len(others) > BUDGET_FILES:
        bd.warns.append(("pack", f"{len(others)} non-SKILL files > operating budget {BUDGET_FILES}"))
    if chars > 6_000_000:
        bd.fails.append(("pack", f"{chars} chars > 6M delivery limit"))
    elif chars > BUDGET_CHARS:
        bd.warns.append(("pack", f"{chars} chars > operating budget {BUDGET_CHARS}"))
    for f in files:
        if f.stat().st_size > 1_000_000:
            bd.warns.append((kc.rel(f, pack), "file larger than 1 MB"))
    return checks, len(others), chars


def score(checks, per_check):
    scan_checks = [c for n, c in checks.items() if n not in ("frontmatter", "budget")]
    s = 100
    for c in scan_checks:
        if c.fails:
            s -= 20
        elif c.warns:
            s -= 5 if per_check else 5 * len(c.warns)
    return max(s, 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, default=kc.PACK)
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--per-check-warnings", action="store_true")
    args = ap.parse_args()
    pack = args.pack.resolve()
    if not pack.is_dir():
        print(f"no such folder: {pack}", file=sys.stderr)
        return 2
    checks, nfiles, chars = run(pack)
    est_item = score(checks, per_check=False)
    est_check = score(checks, per_check=True)
    if args.json:
        print(json.dumps({"files": nfiles, "chars": chars, "score_per_warning": est_item,
                          "score_per_check": est_check,
                          "checks": {n: {"status": c.status, "fails": c.fails, "warns": c.warns}
                                     for n, c in checks.items()}}, indent=2))
    else:
        print(f"Pack: {pack}\nNon-SKILL files: {nfiles} · text chars: {chars:,}\n")
        for n, c in checks.items():
            print(f"[{c.status.upper():4}] {n}")
            for where, what in c.fails:
                print(f"        FAIL {where}: {what}")
            for where, what in c.warns:
                print(f"        warn {where}: {what}")
        print(f"\nEstimated score: {est_item}/100 (-5 per warning) · {est_check}/100 (-5 per warned check)")
    return 1 if any(c.fails for c in checks.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
