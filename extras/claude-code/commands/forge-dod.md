---
description: Run a Vertical Forge Definition of Done check
argument-hint: "<feature F-### | phase-<name> | prototype | mvp | production>"
---

Run `python3 <pack root>/scripts/dod_check.py --project . --level $ARGUMENTS` (for a feature: `--level feature --feature F-###`). Explain failures and missing evidence, and ask the listed questions; never treat manual items as passed.

The Vertical Forge pack root (`<pack root>`) is the folder named in the project's CLAUDE.md, default `.vertical-forge/`.
