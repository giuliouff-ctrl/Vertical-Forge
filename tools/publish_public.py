"""Publish the public snapshot of this workspace to GitHub (decision D-041).

Maintainer tool (not uploaded).

The public repository holds everything except the paid skill pack: `pack/`, `src/` and
`listing/` are left out. Its history is separate from the private local history. Each
run adds one snapshot commit on branch `public`, which tracks origin/main and lives in
the worktree `.worktrees/public`. That commit is authored with the GitHub noreply
address. PUBLIC-README.md becomes README.md, and the remote LICENSE is kept.

Usage:
  python3 tools/publish_public.py              # build the snapshot commit only
  python3 tools/publish_public.py --push       # build it, then push public -> origin/main
  python3 tools/publish_public.py --dry-run    # list what would be published
Exit codes: 0 ok, 1 git error or unsafe state, 2 usage error.
"""
import argparse
import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / ".worktrees" / "public"
EXCLUDE_TOP = {"pack", "src", "listing", "PUBLIC-README.md"}
KEEP_IN_PUBLIC = {".git", "LICENSE"}
AUTHOR_NAME = "giuliouff-ctrl"
AUTHOR_EMAIL = "277224068+giuliouff-ctrl@users.noreply.github.com"


def git(*args, cwd=ROOT, capture=True):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=capture)
    if r.returncode != 0:
        err = r.stderr.decode(errors="replace") if capture else ""
        raise SystemExit(f"git {' '.join(args)} failed:\n{err}")
    return r.stdout if capture else b""


def published_members(tar):
    for m in tar.getmembers():
        top = m.name.split("/", 1)[0]
        if top in EXCLUDE_TOP or m.name.startswith("/") or ".." in Path(m.name).parts:
            continue
        yield m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--push", action="store_true", help="push branch public to origin/main")
    ap.add_argument("--dry-run", action="store_true", help="list the files that would be published")
    ap.add_argument("--message", help="commit message (default: snapshot of main <sha>)")
    a = ap.parse_args()

    if git("status", "--porcelain", "--untracked-files=no").strip():
        print("main has uncommitted changes: commit them first.")
        return 1
    if git("branch", "--show-current").strip() != b"main":
        print("run from the main checkout on branch main.")
        return 1
    sha = git("rev-parse", "--short", "main").decode().strip()
    archive = tarfile.open(fileobj=io.BytesIO(git("archive", "--format=tar", "main")))
    members = list(published_members(archive))
    files = [m for m in members if m.isfile()]
    if a.dry_run:
        for m in files:
            print(m.name)
        print(f"{len(files)} files from main {sha}; left out: {', '.join(sorted(EXCLUDE_TOP))}")
        return 0

    git("fetch", "-q", "origin", "main")
    if not PUBLIC.exists():
        git("worktree", "add", "-q", "-B", "public", str(PUBLIC), "origin/main")
    else:
        git("merge", "-q", "--ff-only", "origin/main", cwd=PUBLIC)

    for child in PUBLIC.iterdir():
        if child.name in KEEP_IN_PUBLIC:
            continue
        shutil.rmtree(child) if child.is_dir() and not child.is_symlink() else child.unlink()
    archive.extractall(PUBLIC, members=members)
    readme = archive.extractfile("PUBLIC-README.md")
    (PUBLIC / "README.md").write_bytes(readme.read())

    git("add", "-A", cwd=PUBLIC)
    if not git("status", "--porcelain", cwd=PUBLIC).strip():
        print("public snapshot already up to date.")
    else:
        msg = a.message or f"chore: sync public snapshot from development workspace ({sha})"
        git("-c", f"user.name={AUTHOR_NAME}", "-c", f"user.email={AUTHOR_EMAIL}",
            "commit", "-q", "-m", msg, cwd=PUBLIC)
        print(f"snapshot committed on branch public: {len(files)} files from main {sha}")
    if a.push:
        git("push", "origin", "public:main", cwd=PUBLIC, capture=False)
        print("pushed public -> origin/main")
    else:
        print("not pushed (use --push)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
