# A2 — Laws gap (branch `cp6/laws`)

Read `research/agents/COMMON.md` first. Brief sections that matter here: §8 (all of it), §4, §15.

## Why
The CP5 evals found these coverage gaps (`evals/RESULTS.md`, `research/CP5-report.md`):
- no national privacy files for Germany, France or Spain;
- no Italian e-invoicing file.

Buyers in these markets get only the EU-level GDPR file today.

## Deliverables

### New law files
Use the exact format of the existing files: read `pack/vertical-forge/references/laws/it/codice-privacy-garante.md` as the model. That means:
- the ```text metadata block (D-027);
- the 11 numbered sections;
- `id` = `<folder>-<stem>`.

| Path | Content |
|---|---|
| `references/laws/de/bdsg-tdddg.md` | BDSG (national GDPR supplement: employee data §26 and its current status after CJEU C-34/21, DPO threshold, scoring), TDDDG (formerly TTDSG) §25 cookies/device access, DSK/BfDI pointers |
| `references/laws/fr/loi-informatique-libertes-cnil.md` | Loi n° 78-17 as amended, age of digital consent 15, health data hosting (HDS) pointer, CNIL cookie guidelines and recommendations |
| `references/laws/es/lopdgdd.md` | LO 3/2018 LOPDGDD (age 14, digital rights incl. workplace digital disconnection and monitoring arts. 87–91), AEPD cookie guide |
| `references/laws/it/fatturazione-elettronica.md` | Italian e-invoicing via SdI: legal basis, scope (B2B, B2C, PA), FatturaPA format and technical specification pointer, conservazione (archiving), what software must do; plus cross-border notes (ViDA, EU e-invoicing directive status) only if confirmed |

All paths are under `pack/vertical-forge/`. Adjust a stem only if a more accurate name is obvious, and note it in your report.

### Sources
Official sources only: gesetze-im-internet.de, legifrance.gouv.fr, cnil.fr, boe.es, aepd.es, normattiva.it, agenziaentrate.gov.it, fatturapa.gov.it, eur-lex.europa.eu.
- `last_verified` = the day you check.
- Anything you cannot confirm on an official page is UNVERIFIED with `confidence: low`.
- Write a verification table (fact → URL → date) in your report, like the CP3 reports (`research/CP3a-report.md` is an example).

### Triggers
New territory triggers in `src/triggers.json` (group `territory`): `de_users`, `fr_users`, `es_users`. Each needs:
- the same shape as `it_users`;
- one question in plain English.

The e-invoicing file uses the existing triggers: `invoicing` together with `it_users` or `eu_establishment`. Decide which and document it.

### Questionnaire
Update `pack/vertical-forge/skills/forge-discovery/references/compliance-questionnaire.md` wherever the territory question lists countries, so it asks about DE/FR/ES. Check `question-bank.md` too.

### Regenerate
On your branch, with no flags (writing is the default; `--check` only verifies):
```bash
python3 tools/laws_index.py
```
```bash
python3 tools/build_embedded.py
```
These regenerate `src/laws-index.json`, `references/laws/index.md`, `references/laws/triggers.md` and the generated scripts.

### Test
Add one applicability test in `tests/test_scripts.py` (`ApplicabilityScriptTest`): a profile with `de_users` + `processes_personal_data` gives `de-bdsg-tdddg` = applicable, and `fr-…` = not applicable when `fr_users` is false.

### LEGAL-UPDATES
Add an entry to `pack/vertical-forge/LEGAL-UPDATES.md` for the new files (you own this file for this task).

## Files you own
- new files under `pack/vertical-forge/references/laws/{de,fr,es}/` and `references/laws/it/fatturazione-elettronica.md`
- `src/triggers.json`
- `pack/vertical-forge/skills/forge-discovery/references/compliance-questionnaire.md` and `question-bank.md`
- generated files: `src/laws-index.json`, `references/laws/index.md`, `references/laws/triggers.md`, `pack/vertical-forge/scripts/*.py`
- `pack/vertical-forge/LEGAL-UPDATES.md`
- `tests/test_scripts.py`

Do not touch existing law files. If one of them needs a cross-link to your new files, put it in "Requests to lead".

## Done when
- All 4 files pass `validate_kb` with 0 errors and 0 warnings.
- The other checks are green (see COMMON).
- Preflight is still 100.
- The file count is still at most 190.
- The verification table and UNVERIFIED list are in `research/agents/A2-report.md`.

## Model note
Run on Opus: accuracy of legal facts is the main risk here. Prefer fewer claims with sources over broad coverage.
