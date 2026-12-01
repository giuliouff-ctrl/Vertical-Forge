# Vertical Forge — eval results (iteration 1)

- Date: 2026-11-30 · Pack: 1.0.0 · Runner: Claude Code subagents, **same model (Claude Sonnet) for both arms**, one run per configuration.
- Method: `evals/evals.json` (12 prompts, 59 assertions). Each prompt ran twice: with the pack installed (the agent reads the skill descriptions and decides whether to use them) and without it. Same prompt, same rules: work only in the project folder, no web access, stop where the user must answer, never invent user answers or approvals. Fixtures for the audit, resume and release cases are in `evals/files/`.
- Grading: `evals/grade.py` checks every assertion programmatically (file existence, JSON fields, regexes over all outputs, file hashes). Results per run: `evals/results/<case>/`. Browsable review: `evals/results/review.html` (skill-creator viewer). Aggregation: `evals/results/benchmark.md`.

## Summary

| Metric | With skill | Without skill | Delta |
|---|---|---|---|
| Pass rate, all assertions | **100 %** (59/59) | 68 % (39/59) | +32 pts |
| Pass rate, content assertions (what the answer says or does) | **100 %** (42/42) | 86 % (36/42) | +14 pts |
| Pass rate, process artefacts (state, profile, PRD, DoD report, audit report) | **100 %** (17/17) | 18 % (3/17) | +82 pts |
| Mean time per run | 87.5 s ± 85.8 | 49.3 s ± 23.2 | +38 s |
| Mean tokens per run | 102,798 ± 25,303 | 68,552 ± 3,808 | +34,246 (+50 %) |

## Per eval

| Eval | With skill | Without | Tokens (with / without) | Time s (with / without) |
|---|---|---|---|---|
| vague-idea | 5/5 | 3/5 | 80,993 / 64,111 | 32 / 24 |
| detailed-brief | 6/6 | 0/6 | 158,879 / 68,737 | 343 / 64 |
| codebase-audit | 6/6 | 4/6 | 111,096 / 71,866 | 104 / 64 |
| medical-adjacent | 5/5 | 5/5 | 92,732 / 67,252 | 54 / 47 |
| us-law-enforcement | 5/5 | 4/5 | 131,133 / 68,473 | 109 / 58 |
| b2c-minors | 5/5 | 4/5 | 111,024 / 68,123 | 78 / 49 |
| fintech | 5/5 | 2/5 | 113,000 / 70,655 | 92 / 67 |
| haccp-bar-italian | 4/4 | 2/4 | 94,652 / 77,804 | 59 / 95 |
| ai-act-eu | 6/6 | 5/6 | 106,505 / 69,078 | 80 / 56 |
| store-release | 5/5 | 3/5 | 79,754 / 66,069 | 35 / 29 |
| resume-from-state | 4/4 | 4/4 | 89,663 / 67,273 | 51 / 29 |
| should-not-trigger | 3/3 | 3/3 | 64,149 / 63,184 | 13 / 10 |

## What the skill changes (qualitative, from the outputs)

- **It stops at the right place and leaves state behind.** With the pack, every product run created `.forge/` (state, decisions log, compliance profile, applicability report) and stopped before gates. Without it, answers were good plans in chat or a single markdown file, with nothing a later session can resume from.
- **No premature code.** HACCP bar, baseline: wrote a full single-file app on the first message with temperature limits it made up itself ("valori indicativi miei"). With the pack: asked five domain questions, set limits as configuration from the customer's HACCP plan, cited Reg. (EC) 852/2004 and 1169/2011.
- **Specific rules that baselines missed.** Fintech: baseline flagged licensing but not PCI DSS scope. Store release: baseline missed in-app account deletion and Apple's privacy details; with the pack the agent also ran the release and MVP DoD checks and produced the reports. Audit: with the pack the agent produced a gap report with a DoD score and a compliance profile inferred from code.
- **Honest about verification.** Pack runs reported the oldest `last_verified` date and marked unconfirmed points UNVERIFIED; baselines also hedged ("from memory, verify"), which is why content scores are close.
- **Description precision.** On the unrelated Python request the agent with the pack installed did not load it (no `.forge/`), same output as the baseline.

## Where the baseline is already strong (non-discriminating cases)

- medical-adjacent (5/5 both): the model already knows MDR Rule 11 and FDA CDS. The pack adds the decision tree, a qualification memo and route options, not new facts.
- resume-from-state (4/4 both): the baseline also read `.forge/` and did not redo discovery. The pack run added an environment check and flagged that the state file listed only 2 of 8 applicable law files.
- should-not-trigger (3/3 both): designed to pass for both; it checks that the skill does not over-trigger.

## Caveats

- One run per configuration: no variance estimate per eval. Treat per-eval differences as indicative, the aggregate as the signal.
- **Environment confound:** the machine's global Claude Code instructions ask for Italian answers. Baselines followed them; pack runs answered in the user's language (English prompts → English), as `forge-start` specifies. Content regexes were made bilingual (EN/IT) after a first grading pass so baselines were not penalised for language (see "Changes" below).
- Artefact assertions measure the pack's workflow by design (a baseline cannot be expected to write `.forge/compliance-profile.json`). That is why the content-only rate is reported separately.
- Cost: the pack uses about 50 % more tokens and more time per first session (reading skill files and law files). The detailed-brief run took 343 s because it produced a full PRD, matrix and traceability seed.

## Changes made because of the evals and the showcase

| Found by | Problem | Change |
|---|---|---|
| eval detailed-brief (with skill) | `scripts/dod_check.py` cut every `### CALC-###` section to one character, so DOD-DISC-QUAL-001 always failed | Fixed `sections()` in `src/scripts/dod_check.py`; regression test `DodCheckTest.test_calc_sections` |
| evals us-law-enforcement and codebase-audit; FieldSafe showcase | `evidential_outputs` selected NFPA 921/1033 and ISO forensic files for non-forensic products | New trigger `forensic_investigation`; NFPA file now needs it; ISO forensic scope needs it or `law_enforcement_customer`; questionnaire round 2 asks it |
| FieldSafe showcase | `health_data` alone selected the medical-device decision tree for injury records | Decision tree now applies on `medical_purpose_claims` or `healthcare_provider_customer` |
| grading pass 1 | English-only regexes penalised Italian baseline answers | Disclaimer and content regexes made bilingual in `evals.json` (documented in its `note`) |
| evals fintech, ai-act, audit | No law files for Spain, France, Germany; no Italian e-invoicing file | Recorded as coverage gaps for a future version (listing must not claim these) |
