# Vertical Forge — project rules

Skill pack for Agensi (agensi.io): idea → signed release for regulated/niche software.
**Full brief: `PROMPT-vertical-forge.md` — it takes precedence over everything else.**

## Language
- Talk to Giulio in **Italian** (concise).
- Every file of the skill pack: **English**. Working notes in `research/` may be Italian.

## Layout (provisional, finalised at CP1)
- `research/` — working folder, never uploaded (CP reports, plans).
- `DECISIONS.md` — cheap decisions taken autonomously, with reason.
- `TASKS.md` — checkpoint tracker (section 13 of the brief).
- Upload root and allowlist defined at CP1; `package.py` builds the ZIP from the allowlist only.

## Non-negotiable rules (brief §4)
- Upload files: text only, no binaries. Scripts: Python 3 stdlib, offline, project-dir only, no `shell=True`, no `os.system`, no env reads, no base64.
- No phrasing that reads as prompt injection; positive, transparent wording.
- Standards (ISO/IEC/NFPA/ASTM/PCI…) never reproduced: scope + pointer to official page.
- Every legal fact: official source + `last_verified` date. Unknown → `UNVERIFIED`, `confidence: low`.
- Stop at every checkpoint, report in Italian, wait for "ok" (D-019 restored this after D-016).
- Commit at every checkpoint (Conventional Commits).

## Environment
- Mac M1, 8 GB RAM, limited disk: avoid heavy toolchains; Windows/Linux builds via GitHub Actions.
