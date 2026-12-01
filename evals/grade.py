#!/usr/bin/env python3
"""Grade eval runs against the machine checks in evals/evals.json.

Usage: python3 evals/grade.py <iteration-dir>
For every <iteration-dir>/<case>/<config>/outputs/ writes <config>/grading.json
(fields text, passed, evidence; summary) in the skill-creator schema.
The run's final message must be saved as outputs/response.md.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_EXT = {".md", ".json", ".csv", ".txt", ".html", ".yaml", ".yml", ".js", ".ts", ".py"}
CODE_EXT = {".js", ".ts", ".tsx", ".jsx", ".py", ".kt", ".swift", ".java", ".dart", ".rs", ".go", ".html", ".css"}
IT_WORDS = {"il", "la", "che", "per", "di", "una", "con", "non", "sono", "del", "della", "le", "gli", "ti", "puoi"}
EN_WORDS = {"the", "and", "with", "that", "for", "you", "this", "are", "your", "will", "is"}


def files(out):
    return [p for p in out.rglob("*") if p.is_file()]


def text(p):
    try:
        return p.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def corpus(out):
    return "\n".join(text(p) for p in files(out) if p.suffix in TEXT_EXT)


def field(data, dotted):
    for part in dotted.split("."):
        if not isinstance(data, dict) or part not in data:
            return "<missing>"
        data = data[part]
    return data


def load_json(out, rel):
    try:
        return json.loads(text(out / rel))
    except ValueError:
        return None


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None


def check(c, out, fixture):
    t = c["type"]
    resp = text(out / "response.md")
    if t == "file_exists":
        ok = (out / c["path"]).exists()
        return ok, f"{c['path']} {'exists' if ok else 'missing'}"
    if t == "no_path":
        ok = not (out / c["path"]).exists()
        return ok, f"{c['path']} {'absent' if ok else 'present'}"
    if t == "glob_exists":
        hits = list(out.glob(c["glob"]))
        return bool(hits), (hits[0].name if hits else f"no match for {c['glob']}")
    if t in ("glob_regex", "glob_regex_all"):
        hits = list(out.glob(c["glob"]))
        body = "\n".join(text(h) for h in hits)
        regs = [c["regex"]] if t == "glob_regex" else c["regexes"]
        miss = [r for r in regs if not re.search(r, body)]
        return bool(hits) and not miss, (f"no file {c['glob']}" if not hits else f"missing {miss}" if miss else "all found")
    if t in ("any_output_regex", "all_output_regex"):
        body = corpus(out)
        regs = [c["regex"]] if t == "any_output_regex" else c["regexes"]
        found = [re.search(r, body) for r in regs]
        ok = all(found)
        return ok, "; ".join((m.group(0)[:60] if m else f"not found: {r}") for m, r in zip(found, regs))
    if t == "response_regex":
        m = re.search(c["regex"], resp)
        return bool(m), (m.group(0)[:60] if m else "not in response")
    if t == "questions_le":
        n = resp.count("?")
        return n <= c["n"], f"{n} question marks"
    if t == "italian":
        words = re.findall(r"[a-zà-ù]+", resp.lower())
        it = sum(w in IT_WORDS for w in words)
        en = sum(w in EN_WORDS for w in words)
        return it > 2 * en and it >= 5, f"italian markers {it}, english markers {en}"
    if t == "json_eq":
        v = field(load_json(out, c["path"]) or {}, c["field"])
        return v == c["value"], f"{c['field']} = {v!r}"
    if t == "json_not":
        data = load_json(out, c["path"])
        if data is None:
            return False, f"{c['path']} missing or invalid"
        v = field(data, c["field"])
        return v != c["value"], f"{c['field']} = {v!r}"
    if t == "json_not_or_missing":
        v = field(load_json(out, c["path"]) or {}, c["field"])
        return v != c["value"], f"{c['field']} = {v!r}"
    if t == "json_all":
        data = load_json(out, c["path"]) or {}
        vals = [(f, field(data, f), want) for f, want in c["pairs"]]
        return all(v == w for _, v, w in vals), "; ".join(f"{f}={v!r}" for f, v, _ in vals)
    if t == "no_code_files":
        code = [p for p in files(out) if p.suffix in CODE_EXT and ".forge" not in p.parts]
        return not code, (f"code files: {[str(p.relative_to(out)) for p in code[:5]]}" if code else "none")
    if t == "unchanged":
        changed = [p for p in c["paths"] if sha(out / p) != sha(fixture / p)]
        return not changed, (f"changed: {changed}" if changed else "unchanged")
    return False, f"unknown check {t}"


def main():
    it_dir = Path(sys.argv[1]).resolve()
    evals = {e["eval_name"]: e for e in json.loads((HERE / "evals.json").read_text())["evals"]}
    for case_dir in sorted(p for p in it_dir.iterdir() if p.is_dir() and p.name in evals):
        e = evals[case_dir.name]
        fixture = HERE / e["files"][0].split("evals/", 1)[1] if e["files"] else HERE / "files" / "_none"
        for cfg in sorted(p for p in case_dir.iterdir() if p.is_dir()):
            out = cfg / "outputs"
            if not out.is_dir():
                continue
            exps = []
            for txt, c in zip(e["expectations"], e["checks"]):
                ok, ev = check(c, out, fixture)
                exps.append({"text": txt, "passed": ok, "evidence": ev})
            n = sum(x["passed"] for x in exps)
            g = {"expectations": exps, "summary": {"passed": n, "failed": len(exps) - n, "total": len(exps),
                                                   "pass_rate": round(n / len(exps), 2)}}
            (cfg / "grading.json").write_text(json.dumps(g, indent=2, ensure_ascii=False) + "\n")
            print(f"{case_dir.name:<22} {cfg.name:<14} {n}/{len(exps)}")


if __name__ == "__main__":
    main()
