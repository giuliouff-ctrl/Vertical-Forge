"""Shared helpers for Vertical Forge maintainer tools (stdlib only, offline)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "pack" / "vertical-forge"
SRC = ROOT / "src"

TEXT_EXT = {".md", ".json", ".csv", ".py", ".txt"}
PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|XXX)\b|lorem ipsum", re.IGNORECASE)
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Backticked or link-target paths rooted at a top-level pack folder.
PATH_REF_RE = re.compile(
    r"(?<![\w./-])((?:skills|references|templates|scripts|showcase)/[A-Za-z0-9_./<>*-]+)"
)


def read(path):
    return Path(path).read_text(encoding="utf-8")


def pack_files(pack=PACK):
    return sorted(p for p in Path(pack).rglob("*") if p.is_file())


def rel(path, base=PACK):
    return Path(path).relative_to(base).as_posix()


def parse_frontmatter(text):
    """Return (dict, body) for a minimal YAML frontmatter block.

    Supports `key: value`, quoted values and one level of nested mapping,
    which is all the pack uses.
    """
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    block = text[4:end]
    body = text[end + 4:].lstrip("\n")
    data, parent = {}, None
    for line in block.splitlines():
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        key, _, value = line.strip().partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if indent and parent is not None:
            data[parent][key] = value
        elif value == "":
            data[key] = {}
            parent = key
        else:
            data[key] = value
            parent = None
    return data, body


def path_refs(text):
    """Yield pack-relative path references found in markdown text."""
    for m in PATH_REF_RE.finditer(text):
        ref = m.group(1).rstrip(".,;:)")
        if "<" in ref or "*" in ref:
            continue  # pattern or placeholder, not a concrete file
        yield ref


def load_json(path):
    return json.loads(read(path))


def planned_files():
    p = SRC / "planned-files.json"
    if not p.exists():
        return {}
    return load_json(p).get("files", {})


def trigger_ids():
    data = load_json(SRC / "triggers.json")
    return {t["id"] for g in data["groups"] for t in g["triggers"]}
