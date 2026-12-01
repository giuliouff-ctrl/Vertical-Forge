"""Applicability engine core (stdlib only, no file access).

Evaluates a law file's `applies_when` rule against a compliance profile.
Maintainer module: CP4 `build_embedded.py` inlines this code and the laws
index into `scripts/applicability.py`, which buyers run in isolation.

Rule:    {"any": [ids], "all": [ids], "none": [ids]}  (any/all/none optional,
         at least one of any/all present)
Profile: {"answers": {trigger_id: {"value": true | false | "unknown"}}}
         Missing triggers count as unknown.

Results:
  applicable            the rule holds using only true answers
  possibly applicable   the rule would hold if some unknown answers were true
  not applicable        the rule cannot hold whatever the unknowns turn out to be
"""

APPLICABLE = "applicable"
POSSIBLE = "possibly applicable"
NOT_APPLICABLE = "not applicable"
_ORDER = {APPLICABLE: 0, POSSIBLE: 1, NOT_APPLICABLE: 2}


def answer(profile, trigger):
    """Return True, False or None (unknown) for a trigger."""
    entry = (profile or {}).get("answers", {}).get(trigger)
    value = entry.get("value") if isinstance(entry, dict) else entry
    if value is True or value is False:
        return value
    if isinstance(value, str) and value.lower() in ("true", "false"):
        return value.lower() == "true"
    return None


def evaluate(rule, profile):
    """Return (result, true_triggers, unknown_triggers) for one rule."""
    any_ids, all_ids, none_ids = rule.get("any", []), rule.get("all", []), rule.get("none", [])
    vals = {t: answer(profile, t) for t in set(any_ids) | set(all_ids) | set(none_ids)}
    true_ids = sorted(t for t in vals if vals[t] is True and t not in none_ids)
    unknown = set()
    possible = False

    if all_ids:
        if any(vals[t] is False for t in all_ids):
            return NOT_APPLICABLE, [], []
        unknown |= {t for t in all_ids if vals[t] is None}
    if any_ids:
        if not any(vals[t] is True for t in any_ids):
            if all(vals[t] is False for t in any_ids):
                return NOT_APPLICABLE, [], []
            unknown |= {t for t in any_ids if vals[t] is None}
    if none_ids:
        if any(vals[t] is True for t in none_ids):
            return NOT_APPLICABLE, [], []
        unknown |= {t for t in none_ids if vals[t] is None}

    possible = bool(unknown)
    return (POSSIBLE if possible else APPLICABLE), true_ids, sorted(unknown)


def assess(index, profile):
    """Evaluate every law in the index; return rows sorted by result then id."""
    rows = []
    for law in index["laws"]:
        result, because, clarify = evaluate(law["applies_when"], profile)
        rows.append({"id": law["id"], "path": law["path"], "title": law["title"],
                     "status": law["status"], "last_verified": law["last_verified"],
                     "result": result, "because": because, "clarify": clarify})
    rows.sort(key=lambda r: (_ORDER[r["result"]], r["id"]))
    return rows


def oldest_verified(rows):
    """Oldest last_verified date among applicable and possibly applicable rows."""
    dates = [r["last_verified"] for r in rows if r["result"] != NOT_APPLICABLE]
    return min(dates) if dates else None
