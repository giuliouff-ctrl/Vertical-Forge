# CP4 — Script, test, extras Claude Code

- Data: **2026-11-30** · Stato: in attesa di approvazione

## 1. Cosa c'è

**Script per l'acquirente** (`pack/vertical-forge/scripts/`, generati, autonomi):

| Script | Fa | CLI |
|---|---|---|
| `forge_init.py` | Crea `.forge/` (state.json, decisions-log, adr/, evidence/, docs/compliance/) | `--project --name --language --ui-languages --maturity --audit --force` |
| `forge_status.py` | Stato in una schermata: fase, gate, DoD, tracciabilità, rischi, freschezza legale, prossimo passo | `--project --json` |
| `applicability.py` | Motore di applicabilità con indice delle 78 leggi incorporato; versione pack e `last_verified` più vecchio | `--project --profile --json --write` |
| `dod_check.py` | Valuta un livello DoD (92 regole incorporate, livelli cumulativi), scrive il report | `--project --level --feature --json --no-write` |
| `traceability_check.py` | 7 regole sulla tracciabilità + test orfani | `--project --target --tests-dir --json` |

Tutti: `--help` con codici di uscita, solo libreria standard, offline, leggono/scrivono solo dentro `--project` (percorsi fuori → errore). Codici: 0 ok, 1 problemi, 2 uso errato; `dod_check` 3 = restano solo domande per l'utente.

**Strumenti del manutentore** (`tools/`, non caricati): `build_embedded.py` (genera gli script dai sorgenti `src/scripts/` con codice e dati incorporati, D-033), `check_freshness.py` (90/30 giorni + key_dates passate), `package.py` (controlli → ZIP da allowlist + manifest con sha256).

**Extras Claude Code** (`extras/claude-code/`, solo repo, D-006/D-035): 4 subagent (domain-researcher, compliance-reviewer, qa-verifier, release-engineer), 6 comandi (`/forge-start`, `/forge-status`, `/forge-gate`, `/forge-dod`, `/forge-compliance`, `/forge-release`), `INSTALL.md` (formati verificati sulla doc Claude Code del 2026-11-30; nessun hook incluso).

## 2. Verifiche

| Strumento | Esito |
|---|---|
| `tests/` | **34 test verdi** (16 nuovi: ogni script copiato da solo in cartella vuota funziona; init, applicabilità, tracciabilità, DoD con waiver/conferme/n.a., status, freschezza, package) |
| `validate_kb.py` | **0 errori, 0 warning** |
| `preflight_agensi.py` | **tutto PASS, stima 100/100** (anche sugli script) |
| `package.py --dry-run` | OK: 171 file (6 SKILL.md + 165 altri, budget 190), 968k caratteri (budget 3M) |
| Prova manuale | Progetto demo: init → profilo → applicability (GDPR, D.Lgs. 81 ecc.) → dod_check → status |

## 3. Decisioni

- D-033: script generati con marcatori di incorporamento; test di autonomia.
- D-034: freschezza e package restano strumenti del manutentore; prove e voci manuali passano solo se confermate in `dod-config.json` (`confirmed`); exit code 3.
- D-035: extras in `extras/claude-code/`, fuori dall'upload.

Aggiornati anche: legenda delle checklist DoD (campo `confirmed`, codici di uscita), CHANGELOG.

## 4. Da sapere

- `check_freshness.py` oggi: nulla da riverificare. Al CP6 i file del 29/11 andranno riverificati se si supera la soglia (regola "≤ 30 giorni al packaging" di `validate_kb`).
- Restano 4 file pianificati (showcase, CP5).

## 5. Prossimo passo

**CP5**: almeno 12 eval con/senza skill → `evals/RESULTS.md`; showcase FieldSafe fino a MVP in `showcase-app/` (D-017, D-018) e 4 file di sintesi in `showcase/`.
