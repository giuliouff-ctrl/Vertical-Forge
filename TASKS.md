# Checkpoint tracker (brief §13)

Legend: [ ] todo · [~] in progress · [x] done (approved by Giulio)

## CP0 — Research (§3) → `research/CP0-report.md`
- [x] 0.1 Agensi creator docs: pack ZIP structure, frontmatter, limits, file types, scripts, listing fields, updates/versioning, scan rules
- [x] 0.2 Agent Skills open standard + current Claude Code docs (skills, plugins, subagents, commands, hooks)
- [x] 0.3 Cross-agent compatibility: Cursor, Codex CLI, Gemini CLI, GitHub Copilot
- [x] 0.4 Competitive landscape on Agensi (5 categories) + gap
- [x] 0.5 IGNIS lessons (`~/arson`)
- [x] 0.6 Report + stop (approved 2026-11-28, A–E accepted)

## CP1 — Pack architecture → `research/CP1-plan.md` (approved 2026-11-28, D-016)
- [x] Final tree, adjusted to Agensi pack format
- [x] Exact frontmatter descriptions for every skill
- [x] Domain pack list (add/remove with reasons)
- [x] 3 name proposals with Agensi availability check
- [x] Showcase choice (FieldSafe + up to 2 alternatives)
- [x] Default-stack ADR question (Tauri/Expo vs alternatives)
- [x] Plan CP2–CP6 with effort estimate
- [x] Report (recommended choices adopted, D-016)

## CP2 — Core skills (2a + 2b in one segment, D-019) — awaiting approval
- [x] Orchestrator `forge-start` + 5 sub-skills, 37 local references
- [x] `skills/forge-start/references/lifecycle.md` + glossary
- [x] DoD system: 102 rules in `src/dod/*.json`, 9 rendered checklists
- [x] 24 templates
- [x] Domain-pack template + 5 domain packs (sources checked 2026-11-28)
- [x] Stack components verified (snapshot in `stack-profiles.md`)
- [x] `validate_kb.py` 0 errors (87 warnings = planned CP3–CP5 files) · `preflight_agensi.py` 0 fails, est. 100/100 · 10 tests green
- [x] Report + stop (approved 2026-11-29: "Ok, vai al CP3a")
- CP4 notes: scripts must support the CLI already documented: `forge_init.py --project --name --language --maturity --audit`; `dod_check.py --project --level --feature`; `applicability.py --project --json --write`; `traceability_check.py --project --tests-dir`; `forge_status.py --project`.

## CP3a — Laws EU + Italy (+ verification table)
- [x] `references/laws/README.md` (format, markers, freshness, disclaimer)
- [x] 12 EU files + 4 Italy files, verified 2026-11-29 (table in `research/CP3a-report.md`)
- [x] `validate_kb` checks law metadata (enums, JSON, triggers, id); 12 tests green
- [x] Report + stop (approved 2026-11-29)
## CP3b — Laws US federal + states (+ verification table)
- [x] 4 US federal files + 7 US state files, verified 2026-11-29 (table in `research/CP3b-report.md`)
- [x] Planned-file entries for CP3b removed; LEGAL-UPDATES rows added
- [x] Report + stop (approved 2026-11-30)
## CP3c — Laws UK, CH, CA, rest of world (+ verification table)
- [x] 5 UK + 1 CH + 4 Canada + 7 rest-of-world files, verified 2026-11-30 (table in `research/CP3c-report.md`)
- [x] Planned-file entries for CP3c removed; LEGAL-UPDATES rows added
- [x] Report + stop (approved 2026-11-30)
## CP3d — Sector packs + cross-cutting + `triggers.json` + applicability engine (+ tests)
- [x] 26 sector files + 9 cross-cutting files, verified 2026-11-30 (table in `research/CP3d-report.md`)
- [x] `tools/laws_index.py` → `src/laws-index.json`, `index.md`, `triggers.md`; `validate_kb` checks sync
- [x] `tools/applicability_core.py` + 6 tests (18 total green)
- [x] Report + stop (approved 2026-11-30)

## CP4 — Scripts + tests + Claude Code extras
- [x] Buyer scripts (generated, standalone): forge_init, forge_status, applicability, dod_check, traceability_check
- [x] Maintainer tools: build_embedded, check_freshness, package (+ existing validate_kb, preflight_agensi, laws_index, render_dod)
- [x] Tests green (34); preflight 100/100; package dry run OK
- [x] `extras/claude-code/` (repo only, not uploaded — D-006): 4 subagents, 6 commands, INSTALL.md
- [x] Report + stop (approved 2026-11-30)

## CP5 — Evals + showcase
- [x] 12 evals with vs without skill → `evals/RESULTS.md` (100 % vs 68 %)
- [x] FieldSafe to MVP in `showcase-app/` (19/21 MVP DoD; signed build + browser restore open) → `showcase/`
- [x] CP5 report in Italian (research/CP5-report.md) + stop (Giulio moved on to CP6 on 2026-11-30: "dammi tutto per far partire i 4 agenti")

## CP6 — Packaging + listing + business (4 agents, D-039; briefs in research/agents/)
- [x] A2 laws gap: DE/FR/ES privacy + IT e-invoicing (merged ea0b93c; report research/agents/A2-report.md)
- [x] A3 listing/ copy, Agensi comparison, launch deal (merged af6afc0; report research/agents/A3-report.md)
- [x] A4 QA: store.js IndexedDB fix, backup restore confirmed, DE genitives, pack-only check (merged; report research/agents/A4-report.md). Non-Claude run: not tested (Giulio's choice)
- [x] Lead: merge, regenerate, README install fixed (D-043), MAINTENANCE.md (D-044), GDPR/ePrivacy cross-links, listing numbers (82 law files, 17 jurisdictions), CHANGELOG
- [x] Public GitHub snapshot (D-041, tools/publish_public.py)
- [x] Listing screenshots redone by the lead at desktop width from real outputs (headless Chromium); mock session replaced by the benchmark (06-benchmark.png)
- [ ] Before go-live: native DE/ES review of FieldSafe strings (A4 list); screen-reader pass; A-003 legal reviewer
- [x] Upload ZIP via `package.py --release` + manifest (dist/vertical-forge-1.0.0.zip, 180 files, 2026-12-05)
- [x] Final acceptance (§16) + final report in Italian (research/CP6-report.md) + stop — awaiting Giulio's upload on Agensi before 2026-12-29
