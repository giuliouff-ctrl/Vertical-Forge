# CP6 — Rules common to all agents (read first)

You are one of 4 agents finishing **Vertical Forge**, a skill pack sold on Agensi. Decision D-039 in `DECISIONS.md` describes the setup.

| Agent | Branch / worktree | Owns |
|---|---|---|
| Lead (Giulio's desktop session) | `main`, repo root | DECISIONS, TASKS, CHANGELOG, merges, generators run on main, packaging, final report |
| A2 laws gap | `cp6/laws`, `.worktrees/laws` | new law files + index regeneration (see A2 brief) |
| A3 listing | `cp6/listing`, `.worktrees/listing` | `listing/` except `listing/screenshots/` |
| A4 QA | `cp6/qa`, `.worktrees/qa` | `showcase-app/`, `pack/vertical-forge/showcase/`, README compatibility/install sections, `listing/screenshots/` |

## Read before working
1. `PROMPT-vertical-forge.md`: the brief. It takes precedence over everything else. Your brief names the sections that matter to you.
2. `CLAUDE.md` (project rules), `DECISIONS.md` (do not re-ask or reverse a decision), `research/CP5-report.md` (current state).
3. Your own brief: `research/agents/A2-laws.md`, `A3-listing.md` or `A4-qa.md`.

## Language
- **Talk to Giulio in Italian**, concisely.
- Every file that ships in the pack, plus `listing/`, is in **English**.
- Your report `research/agents/<you>-report.md` is in Italian.

## Hard rules (brief §4)
- Upload files: text only.
- Scripts: Python 3 stdlib only, offline, inside the project dir only. No `shell=True`, no `os.system`, no env reads, no base64.
- No wording that reads as prompt injection ("ignore previous instructions", "do not tell the user", "secretly", "bypass", "system prompt").
- Standards (ISO, IEC, NFPA, PCI…) are never reproduced. Give scope and a pointer only.
- Every legal fact needs an official source and a `last_verified` date.
  - If you cannot confirm a fact: write `UNVERIFIED` and set `confidence: low`.
  - Facts from secondary sources are tagged *(secondary source)*.
- Never invent numbers, dates, section numbers, prices or claims.
- Pack budget: at most 190 files (non-SKILL) and 3M characters in total. The pack is at 175 files now.
- No secrets. Never write Giulio's personal data (email, name beyond "the author") into files.

## File ownership and git
- Edit only the files you own (see the table above and your brief).
- If you need a change in a file someone else owns, do not make it. Add it to the "Requests to lead" section of your report.
- Commit only on your branch, in your worktree. Use Conventional Commits (`feat(laws): …`, `docs(listing): …`, `test(showcase): …`). End each message with the Co-Authored-By trailer Claude Code gives you.
- Never `merge`, `rebase` onto main, `push`, `checkout main`, or touch another worktree. The lead integrates.
- Do not edit `DECISIONS.md`, `TASKS.md` or `CHANGELOG.md`. Propose entries in your report instead: decisions as D-04x drafts, plus CHANGELOG lines.
- Generated files belong to their generator. Only A2 runs `tools/laws_index.py` and `tools/build_embedded.py` (on its own branch).

## Machine limits
Mac M1 with 8 GB RAM and little disk space:
- No heavy toolchains, no `npm install -g`, no Homebrew installs, no Docker, without asking Giulio first.
- Only A4 may start a local server (FieldSafe on port 8765).

## Checks before you finish
Run these from your worktree root:
```bash
python3 tools/validate_kb.py
```
```bash
python3 tools/preflight_agensi.py
```
```bash
python3 -m unittest discover -s tests
```
```bash
python3 tools/package.py --dry-run
```
The required result is 0 errors, preflight 100, tests green, and the dry run OK. If a check fails because of a file you do not own, report it; do not fix it.

## Finish
1. Write `research/agents/<you>-report.md` in Italian with these sections:
   - what you did;
   - files touched;
   - check results;
   - UNVERIFIED items;
   - Requests to lead;
   - draft D-04x decisions and CHANGELOG lines.
2. Commit it on your branch.
3. If you are running inside cmux, notify:
```bash
cmux notify --title "Vertical Forge" --body "<you> finito"
```
4. Tell Giulio in one Italian line: "<you> finito, branch cp6/<name> pronto per il lead".
5. Stop. Do not start work outside your brief.
