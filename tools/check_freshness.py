#!/usr/bin/env python3
"""List law files that need re-verification.

Maintainer tool (not uploaded). A file is stale when its last_verified date is
older than the threshold: 90 days by default, 30 days when its status includes
"partially applicable", "adopted, not yet applicable" or "proposal/amendment
pending", or its confidence is low (brief section 8.5). Also lists key_dates
that have passed since the file was last verified (the text may need updating).

Usage: python3 tools/check_freshness.py [--days 90] [--pending-days 30] [--today YYYY-MM-DD] [--json]
Exit codes: 0 nothing stale, 1 stale files or passed key dates found, 2 usage error.
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import laws_index  # noqa: E402

PENDING = ("partially applicable", "adopted, not yet applicable", "proposal/amendment pending")


def check(laws, today, days=90, pending_days=30):
    stale, passed = [], []
    for law in laws:
        verified = date.fromisoformat(law["last_verified"])
        short = any(s in law["status"] for s in PENDING) or law["confidence"] == "low"
        limit = pending_days if short else days
        age = (today - verified).days
        if age > limit:
            stale.append({"id": law["id"], "path": law["path"], "last_verified": law["last_verified"],
                          "age_days": age, "limit_days": limit})
        for kd in law["key_dates"]:
            when = date.fromisoformat(kd["date"])
            if verified < when <= today:
                passed.append({"id": law["id"], "path": law["path"], "date": kd["date"], "what": kd["what"]})
    return stale, passed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=int, default=90, help="threshold for files in force (default 90)")
    ap.add_argument("--pending-days", type=int, default=30, help="threshold for pending/phased/low-confidence files (default 30)")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD)")
    ap.add_argument("--json", action="store_true", help="print JSON")
    args = ap.parse_args()
    try:
        today = date.fromisoformat(args.today) if args.today else date.today()
    except ValueError:
        print("error: --today must be YYYY-MM-DD")
        return 2
    laws = laws_index.build()["laws"]
    stale, passed = check(laws, today, args.days, args.pending_days)
    if args.json:
        print(json.dumps({"today": today.isoformat(), "files": len(laws), "stale": stale, "key_dates_passed": passed}, indent=2))
    else:
        print(f"Freshness check {today} · {len(laws)} law files · oldest last_verified "
              f"{min(l['last_verified'] for l in laws)}")
        for s in stale:
            print(f"  STALE  {s['path']}  verified {s['last_verified']} ({s['age_days']} > {s['limit_days']} days)")
        for p in passed:
            print(f"  DATE   {p['path']}  {p['date']} passed: {p['what']}")
        print("OK: nothing to re-verify." if not (stale or passed) else
              f"{len(stale)} stale file(s), {len(passed)} key date(s) passed since verification.")
    return 1 if (stale or passed) else 0


if __name__ == "__main__":
    sys.exit(main())
