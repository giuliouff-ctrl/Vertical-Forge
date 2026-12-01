# A2 — Laws gap — report (branch `cp6/laws`)

## Cosa ho fatto
Colmate le lacune di copertura trovate negli eval CP5: aggiunti i file privacy nazionali per Germania, Francia e Spagna e il file italiano sulla fatturazione elettronica. Aggiornati trigger, questionario, test, indici generati e log degli aggiornamenti legali.

I file `de/bdsg-tdddg.md` e `fr/loi-informatique-libertes-cnil.md` erano già presenti (lavoro di una sessione precedente, datati 2026-12-01): verificati, formato corretto, lasciati nel merito ma corretto un link rotto in `fr` (vedi sotto). Creati ex novo `es/lopdgdd.md` e `it/fatturazione-elettronica.md`.

### File legge nuovi (4)
| File | id | applies_when |
|---|---|---|
| `references/laws/de/bdsg-tdddg.md` | `de-bdsg-tdddg` | all: `de_users`, `processes_personal_data` |
| `references/laws/fr/loi-informatique-libertes-cnil.md` | `fr-loi-informatique-libertes-cnil` | all: `fr_users`, `processes_personal_data` |
| `references/laws/es/lopdgdd.md` | `es-lopdgdd` | all: `es_users`, `processes_personal_data` |
| `references/laws/it/fatturazione-elettronica.md` | `it-fatturazione-elettronica` | all: `invoicing`, `it_users` |

Tutti con blocco metadati ```text (D-027), 11 sezioni numerate, `id = <cartella>-<stem>`, fonti ufficiali, `last_verified: 2026-12-01`, `confidence: medium`. Nessuno stem modificato rispetto al brief.

### Decisione sui trigger del file e-fattura
Scelto `{"all": ["invoicing", "it_users"]}` (non `eu_establishment`): l'obbligo SdI riguarda i soggetti passivi IVA residenti/stabiliti/identificati in Italia, quindi `it_users` (che copre lo stabilimento in Italia) è il match corretto; `eu_establishment` sarebbe troppo largo.

### Trigger nuovi (territory)
Aggiunti in `src/triggers.json` dopo `it_users`, stessa forma: `de_users`, `fr_users`, `es_users` (una domanda in inglese ciascuno).

### Questionario / question-bank
Aggiornata la domanda sul territorio in `compliance-questionnaire.md` (Round 1 Q1) e in `question-bank.md` (Q27): ora segnalano che esistono file nazionali per Italia, Germania, Francia e Spagna.

### Test
Aggiunto `test_national_privacy_files` in `ApplicabilityScriptTest` (`tests/test_scripts.py`): profilo con `de_users` + `processes_personal_data` → `de-bdsg-tdddg` = applicable; `fr-loi-informatique-libertes-cnil` = not applicable con `fr_users` = false. Passa.

### Rigenerazione
`python3 tools/laws_index.py` e `python3 tools/build_embedded.py` sul branch: aggiornati `src/laws-index.json`, `references/laws/index.md` (82 file), `references/laws/triggers.md`, `scripts/applicability.py`.

### LEGAL-UPDATES
Aggiunte 3 righe (DE/FR/ES, IT e-fattura, nuovi trigger + indice).

### Fix link rotto
`fr/loi-informatique-libertes-cnil.md` puntava a `references/laws/sectors/health-mdr-samd.md` (inesistente) → corretto in `references/laws/sectors/health-ehds.md`. Era l'unico errore di riferimento rilevato da validate_kb oltre ai trigger mancanti.

## File toccati
- Nuovi: `references/laws/es/lopdgdd.md`, `references/laws/it/fatturazione-elettronica.md`
- Preesistenti verificati: `references/laws/de/bdsg-tdddg.md`, `references/laws/fr/loi-informatique-libertes-cnil.md` (quest'ultimo: fix link)
- `src/triggers.json`
- `skills/forge-discovery/references/compliance-questionnaire.md`, `question-bank.md`
- `tests/test_scripts.py`
- `pack/vertical-forge/LEGAL-UPDATES.md`
- Generati: `src/laws-index.json`, `references/laws/index.md`, `references/laws/triggers.md`, `scripts/applicability.py`
- `research/agents/A2-report.md`

## Risultati dei check (dal worktree)
- `validate_kb.py`: **0 errori, 0 warning**
- `preflight_agensi.py`: **100/100**
- `unittest discover -s tests`: **36 test OK**
- `package.py --dry-run`: **OK**, 179 file (≤190), 1.018.230 caratteri (≤3M)

## Tabella di verifica (fatto → URL → data)
Tutti verificati 2026-12-01 salvo i file DE/FR che riportano già le proprie date (2026-12-01).

### Germania (verificato in sessione precedente, confermato)
| Fatto | URL | Data |
|---|---|---|
| BDSG testo consolidato | https://www.gesetze-im-internet.de/bdsg_2018/ | 2026-12-01 |
| §26 (dati dipendenti), §38 (DPO soglia 20), §37a (scoring) | gesetze-im-internet.de/bdsg_2018/__26/__38/__37a.html | 2026-12-01 |
| §25 TDDDG (cookie) | https://www.gesetze-im-internet.de/ttdsg/__25.html | 2026-12-01 |
| CJEU C-34/21 (dati dipendenti) | https://curia.europa.eu/juris/liste.jsf?num=C-34/21 | 2026-12-01 |

### Francia
| Fatto | URL | Data |
|---|---|---|
| Loi 78-17 testo consolidato | https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000886460 | 2026-12-01 |
| Età consenso digitale 15 | https://www.cnil.fr/fr/recommandation-4-rechercher-le-consentement-dun-parent-pour-les-mineurs-de-moins-de-15-ans | 2026-12-01 |
| HDS art. L1111-8 CSP | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049577902 | 2026-12-01 |
| Linee guida cookie CNIL (2020-091/092) | https://www.cnil.fr/fr/cookies-et-autres-traceurs/regles/cookies/lignes-directrices-modificatives-et-recommandation | 2026-12-01 |

### Spagna
| Fatto | URL | Data |
|---|---|---|
| LOPDGDD testo consolidato | https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673 | 2026-12-01 |
| Età consenso 14 (art. 7) | https://www.aepd.es/preguntas-frecuentes/10-menores-y-educacion/FAQ-1001-... | 2026-12-01 |
| Diritti digitali lavoro artt. 87–90 | BOE consolidato (sopra), Título X | 2026-12-01 |
| Guida cookie AEPD (allineata EDPB 2023, scadenza 2023-01-11) | https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-actualiza-guia-cookies-para-adaptarla-a-nuevas-directrices-cepd ; https://www.aepd.es/guides/guide-on-use-of-cookies.pdf | 2026-12-01 |

### Italia e-fattura
| Fatto | URL | Data |
|---|---|---|
| Base giuridica D.Lgs. 127/2015 art. 1 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2015-08-05;127 | 2026-12-01 |
| Obbligo generale B2B/B2C dal 2019-01-01 | Agenzia Entrate (D.Lgs. 127/2015 aggiornato) | 2026-12-01 |
| Forfettari >25k dal 2022-07-01, tutti dal 2024-01-01 (D.L. 36/2022 art. 18) | https://www.agenziaentrate.gov.it/portale/documents/20143/2891698/Slide+novità+2024... | 2026-12-01 |
| Formato FatturaPA e regole PA | https://www.fatturapa.gov.it/it/norme-e-regole/normativa/ | 2026-12-01 |
| Conservazione (servizio AdE) | FAQ registrazione e conservazione AdE | 2026-12-01 |
| ViDA Council Directive (EU) 2025/516, 11-03-2025, DRR cross-border dal 2030-07-01 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025L0516 | 2026-12-01 |

## Voci UNVERIFIED / confidence low
- **DE** — statuto dedicato sui dati dei dipendenti (Beschäftigtendatengesetz): discusso ma non in vigore; segnato UNVERIFIED nella sezione 7 del file, nessuna affermazione di merito.
- **IT e-fattura** — dettaglio del rollout nazionale cross-border post-ViDA: segnato UNVERIFIED in sezione 7 (soggetto a misure attuative); confermata solo l'adozione della direttiva e le date UE.
- Importi delle sanzioni (DE §42, IT D.Lgs. 471/1997, ES artt. 72–74) non riprodotti: rinvio alle norme vigenti, coerente con brief §4.

## Richieste al lead
- I file legge esistenti NON sono stati modificati (vincolo di proprietà). Valutare cross-link verso i nuovi file nazionali da `eu/gdpr.md` e `eu/eprivacy.md` (es. "regole nazionali: IT/DE/FR/ES"). I nuovi file già linkano verso quelli EU, non viceversa.
- I file `de/` e `fr/` risultano "untracked" perché creati in una sessione precedente: verranno inclusi nel commit di questo branch.

## Bozze decisioni D-04x
- **D-04x** — e-fattura IT mappata su `{all: invoicing, it_users}` anziché `eu_establishment`: l'obbligo SdI è legato a residenza/stabilimento/identificazione IVA in Italia, non all'UE in generale.
- **D-04x** — nuovi trigger territory `de_users`/`fr_users`/`es_users` con stessa forma di `it_users`; copertura privacy nazionale estesa a DE/FR/ES oltre a IT.

## Righe CHANGELOG proposte
- `feat(laws): add national privacy files for Germany (BDSG/TDDDG), France (Loi 78-17/CNIL) and Spain (LOPDGDD)`
- `feat(laws): add Italian e-invoicing (SdI/FatturaPA) law file`
- `feat(laws): add de_users/fr_users/es_users territory triggers; regenerate laws index (82 files)`
