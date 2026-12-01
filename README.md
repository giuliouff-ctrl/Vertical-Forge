# Vertical Forge

A modular skill pack for building professional software from idea to release.

Vertical Forge guides AI coding agents through:
- domain discovery and requirements;
- architecture and implementation;
- compliance review and verification;
- release preparation.

Its goal is to keep project assumptions, decisions, evidence and open questions visible throughout development.

## What this repository contains

This is the **public development workspace** of Vertical Forge. The skill pack itself is distributed separately and is **not included here**. Its skills, regulatory references, templates, Definition of Done rules and buyer scripts live under `pack/` and `src/`, which this repository leaves out.

| Folder | What it holds |
|---|---|
| `showcase-app/` | **FieldSafe**, an offline workplace-safety inspection PWA in vanilla JS, built end to end with the pack:<br>- the app and its tests;<br>- the project record the pack produced (`.forge/`: PRD, compliance matrix, ADRs, threat model, traceability, DoD evidence). |
| `evals/` | Benchmark of 12 tasks run with and without the pack: prompts, fixtures, grading script, per-case results and the summary in [`evals/RESULTS.md`](evals/RESULTS.md). |
| `tools/` | Maintainer tools: knowledge-base validation, laws index, script embedding, freshness check, packaging. They expect `pack/` and `src/`, so they do not run on this repository alone. |
| `tests/` | Tests for the buyer scripts and maintainer tools. They need `pack/`, as above. |
| `extras/claude-code/` | Optional Claude Code subagents and commands for the pack. |
| `research/` | Checkpoint reports and research notes, mostly in Italian. |
| `PROMPT-vertical-forge.md`, `DECISIONS.md`, `TASKS.md` | The project brief, the decision log and the checkpoint tracker. |

## Try FieldSafe

```bash
python3 -m http.server 8765 --directory showcase-app/app
```
Open http://localhost:8765. It is a demo: do not enter real personal data.

To run the tests (Node 20+):
```bash
cd showcase-app/app && node --test tests/*.test.js
```

## Evaluation

With the pack, 59 of 59 assertions passed (100 %); without it, 39 of 59 (68 %). Both arms used the same model, with one run per configuration.

The results report process artefacts and content assertions separately. See [`evals/RESULTS.md`](evals/RESULTS.md) for the method, the per-case results and the limitations, including a language confound and the extra token cost.

## Important

Vertical Forge provides development workflows and reference material. It does not replace qualified legal, security, accessibility or regulatory review. Verify the requirements that apply to each project and jurisdiction against authoritative sources.

## License

The contents of this repository are licensed under the Apache License 2.0; see [`LICENSE`](LICENSE). The Vertical Forge skill pack is not part of this repository and is not covered by this license.
