#!/usr/bin/env python3
"""Build the Agensi upload ZIP from an allowlist, after all checks pass.

Maintainer tool (not uploaded). Steps:
  1. generated files up to date (laws index, DoD checklists, embedded scripts);
  2. validate_kb: no errors (with --release also no warnings, i.e. no planned files left);
  3. preflight_agensi: no failed checks;
  4. collect files under pack/vertical-forge/ whose top-level entry is in ALLOWLIST
     and whose extension is allowed; everything else is excluded;
  5. write dist/vertical-forge-<version>.zip (fixed timestamps, sorted entries) and
     dist/vertical-forge-<version>.manifest.json (sha256 per file, version, totals).

Usage: python3 tools/package.py [--release] [--dry-run]
Exit codes: 0 built, 1 a check failed, 2 usage error.
"""
import argparse
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kb_common as kc  # noqa: E402
import preflight_agensi as pf  # noqa: E402

ALLOWLIST = {"README.md", "CHANGELOG.md", "LEGAL-UPDATES.md", "MAINTENANCE.md", "skills", "references", "templates", "scripts", "showcase"}
ALLOWED_EXT = {".md", ".json", ".csv", ".py", ".txt"}
DIST = kc.ROOT / "dist"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
TOOLS = kc.ROOT / "tools"


def run_tool(name, *args):
    r = subprocess.run([sys.executable, str(TOOLS / name), *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def collect(pack=kc.PACK):
    files, skipped = [], []
    for f in kc.pack_files(pack):
        rel = kc.rel(f, pack)
        top = rel.split("/", 1)[0]
        if top in ALLOWLIST and f.suffix in ALLOWED_EXT and not f.name.startswith("."):
            files.append(f)
        else:
            skipped.append(rel)
    return files, skipped


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--release", action="store_true", help="strict: validate_kb warnings (planned files, stale dates) fail")
    ap.add_argument("--dry-run", action="store_true", help="run checks and list files without writing the ZIP")
    args = ap.parse_args()

    for tool in ("laws_index.py", "render_dod.py", "build_embedded.py"):
        code, out = run_tool(tool, "--check")
        if code:
            print(f"FAIL {tool} --check:\n{out}")
            return 1
    code, out = run_tool("validate_kb.py", *(["--strict"] if args.release else []))
    print(out.strip().splitlines()[-1])
    if code:
        print("FAIL validate_kb")
        return 1
    checks, _, _ = pf.run(kc.PACK)
    failed = [n for n, c in checks.items() if c.status == "fail"]
    print(f"preflight: score {pf.score(checks, per_check=False)} · failed: {', '.join(failed) or 'none'}")
    if failed:
        return 1

    version = kc.read(kc.PACK / "README.md").split("Version **", 1)[1].split("**", 1)[0]
    files, skipped = collect()
    total = sum(len(kc.read(f)) for f in files)
    print(f"files: {len(files)} ({sum(1 for f in files if f.name == 'SKILL.md')} SKILL.md) · chars: {total}"
          + (f" · excluded: {', '.join(skipped)}" if skipped else ""))
    if args.dry_run:
        return 0
    DIST.mkdir(exist_ok=True)
    name = f"vertical-forge-{version}"
    manifest = {"name": "vertical-forge", "version": version, "files": [], "total_files": len(files), "total_chars": total}
    with zipfile.ZipFile(DIST / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            rel = f"vertical-forge/{kc.rel(f)}"
            data = f.read_bytes()
            info = zipfile.ZipInfo(rel, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
            manifest["files"].append({"path": rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
    (DIST / f"{name}.manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"wrote dist/{name}.zip and dist/{name}.manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
