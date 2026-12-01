#!/usr/bin/env python3
"""Render human-readable DoD checklists from src/dod/*.json.

Maintainer tool (not uploaded). Writes pack/vertical-forge/references/dod/<level>.md.
Usage: python3 tools/render_dod.py [--check]
  --check  exit 1 if any rendered file differs from the file on disk (no writes).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "dod"
OUT = ROOT / "pack" / "vertical-forge" / "references" / "dod"

LEGEND = (
    "Check types: **automated** — `scripts/dod_check.py` evaluates it from project files; "
    "**evidence** — passes when a matching file exists under the evidence path and the user confirms it; "
    "**manual** — asked to the user as a question, never passes silently."
)
CONFIG = (
    "Per-project overrides go in `.forge/dod-config.json`, for example "
    "`{\"thresholds\": {\"DOD-MVP-QUAL-001\": 85}, \"waived\": {\"DOD-PROD-QUAL-001\": \"web-only release\"}, "
    "\"confirmed\": {\"DOD-MVP-SEC-002\": \"encryption test reviewed\"}}`. "
    "Waivers need a reason and are listed in every report; `confirmed` records the user's confirmation "
    "of evidence and manual items. Exit codes: 0 all pass, 1 fail or missing evidence, 3 only questions left."
)


def render(d):
    lines = [f"# {d['title']}", "", d["intro"], ""]
    if d.get("includes"):
        inc = ", ".join(f"`{i}.md`" for i in d["includes"])
        lines += [f"**Cumulative:** this level also includes every rule in {inc}.", ""]
    lines += [LEGEND, "", CONFIG, ""]
    lines += ["Run: `python3 scripts/dod_check.py --project . --level " + d["id"].replace("maturity-", "") + "`"
              + (" --feature F-###" if d["id"] == "feature" else ""), ""]
    lines += ["## Checklist", ""]
    for r in d["rules"]:
        cond = ""
        if r.get("applies_if"):
            cond = " _(only if any trigger is true: " + ", ".join(f"`{t}`" for t in r["applies_if"]["any_trigger"]) + ")_"
        lines.append(f"- [ ] **{r['id']}** — {r['title']}{cond}")
        lines.append(f"  - Category: {r['category']} · Check type: {r['check_type']}")
        lines.append(f"  - Check: {r['check']}")
        lines.append(f"  - Pass when: {r['pass_criterion']}")
        if r.get("evidence"):
            lines.append(f"  - Evidence: `{r['evidence']}`")
    lines += ["", "## Machine-readable rules", "",
              f"The same rules are embedded in `scripts/dod_check.py` (level id `{d['id']}`).", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify only, do not write")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    stale = []
    for src in sorted(SRC.glob("*.json")):
        d = json.loads(src.read_text(encoding="utf-8"))
        text = render(d)
        dst = OUT / (src.stem + ".md")
        if args.check:
            if not dst.exists() or dst.read_text(encoding="utf-8") != text:
                stale.append(dst.name)
        else:
            dst.write_text(text, encoding="utf-8")
    if args.check and stale:
        print("stale DoD markdown: " + ", ".join(stale))
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
