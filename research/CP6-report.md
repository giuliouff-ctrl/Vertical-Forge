# CP6 — Report finale (packaging, listing, accettazione §16)

Data: 2026-12-05 · Pack: Vertical Forge 1.0.0 · Commit di riferimento: vedi `git log` (merge A2/A3/A4 + integrazione lead).

## 1. Cosa c'è nello ZIP

`dist/vertical-forge-1.0.0.zip` (446 KB) + `dist/vertical-forge-1.0.0.manifest.json` (sha256 per file). 180 file, 1.025.225 caratteri. I limiti Agensi sono 200 file non-SKILL e 6 M caratteri; il budget del progetto è 190 e 3 M.

| Cartella | File | Contenuto |
|---|---|---|
| `skills/` | 43 | 6 skill: `forge-start` (orchestratore), `forge-discovery`, `forge-architecture`, `forge-build`, `forge-compliance`, `forge-release`, con le loro references |
| `references/` | 100 | 82 file legge (EU, IT, DE, FR, ES, US federale e stati, UK, CH, CA, resto del mondo, settori, trasversali) + indice e trigger; 5 domain pack + template; DoD (102 regole); stack profile |
| `templates/` | 24 | PRD, ADR, threat model, DPIA, RoPA, privacy/cookie notice, EULA, accessibilità, AI notice, VDP, runbook, ecc. |
| `scripts/` | 5 | `forge_init`, `forge_status`, `applicability`, `dod_check`, `traceability_check`. Usano solo la libreria standard, funzionano offline e restano nella cartella del progetto |
| `showcase/` | 4 | FieldSafe: SHOWCASE, report DoD MVP, matrice e altri estratti |
| radice | 4 | README, CHANGELOG, LEGAL-UPDATES, MAINTENANCE |

## 2. Accettazione §16

| Criterio | Esito |
|---|---|
| `preflight_agensi.py`: 0 fail | ✅ 10/10 PASS, punteggio stimato **100/100**, 0 warning |
| `validate_kb.py`: 0 errori, `last_verified` entro 30 giorni | ✅ 0 errori, 0 warning. Date dei file legge: 28 al 2026-11-29, 51 al 2026-11-30, 4 al 2026-12-01. **Lo ZIP va caricato entro il 2026-12-29**, poi i file del 29/11 scadono |
| Script testati, test verdi | ✅ 36 test Python OK · FieldSafe 23/23 (Node) |
| Eval con e senza skill | ✅ 12 casi, 59 asserzioni, nessuna saltata: **100 % contro 68 %** (contenuti 100 contro 86; artefatti di processo 100 contro 18; +50 % token) — `evals/RESULTS.md` |
| FieldSafe arriva al DoD MVP | ✅ 20 pass, 1 needs-evidence (build firmata: serve il keystore del cliente; aperto di proposito, dichiarato come rischio) |
| Pack funzionante con il solo SKILL.md; test non-Claude | ✅ Fallback verificati da A4 per ogni istruzione critica. Test non-Claude: **non eseguito** (scelta tua) e dichiarato nel README e nel listing |
| README con installazione per agente | ✅ Riscritto sui passi ufficiali Agensi: solo sign-in, nessuna API key (D-043) |
| CHANGELOG, LEGAL-UPDATES, MAINTENANCE, versione 1.0.0 | ✅ |
| ZIP da `package.py` con allowlist e manifest | ✅ `package.py --release` (modalità strict) |
| Listing, launch deal, screenshot | ✅ `listing/listing.md`, `launch-deal.md`, 6 screenshot reali in `listing/screenshots/` |

## 3. Limiti noti (da dire, non nascondere)

- Non è consulenza legale: i documenti generati portano l'avviso "draft" e la matrice chiede la revisione di un professionista.
- Testato solo su Claude Code. Codex, Cursor e Copilot dovrebbero funzionare via MCP con sign-in, ma non sono stati provati. Gemini CLI non è nominato da Agensi.
- Senza shell gli script non girano: l'agente segue la stessa logica a mano.
- Senza ricerca web l'agente usa solo i file datati e dichiara cosa non ha potuto ri-verificare.
- Token: +50 % circa alla prima sessione, perché legge skill e file legge.
- Eval: una sola esecuzione per configurazione, stesso modello. Confondente lingua: le baseline rispondevano in italiano, quindi le regex sono bilingui.
- FieldSafe:
  - build firmata mancante;
  - test con screen reader non fatto;
  - revisione madrelingua DE/ES non fatta (4 termini segnalati da A4);
  - A-003 (firma elettronica semplice sufficiente?) aperta per un legale.
- Il profilo FieldSafe non risponde ancora ai nuovi trigger `de_users`, `fr_users` ed `es_users`, quindi in `applicability.py` quei file risultano "da chiarire" (10 anziché 7).

## 4. Voci UNVERIFIED (`confidence` dichiarata nel file)

| File | Punto non confermato |
|---|---|
| `cross-cutting/sbom-expectations.md` | Stato finale degli elementi minimi SBOM aggiornati (consultazione CISA 2025) |
| `cross-cutting/security-standards-frameworks.md` | Pubblicazione di una revisione NIST SSDF |
| `sectors/health-hipaa.md` | Modifiche alla Privacy Rule previste per il 2026 |
| `sectors/health-iec-62304-family-scope.md` | Pubblicazione della 2ª edizione IEC 62304 |
| `sectors/forensics-nfpa-921-1033-scope.md` | Nuova edizione NFPA 1033 |
| `sectors/forensics-eu-it-criminal-procedure-and-led.md` | Misure attuative italiane del regolamento e-Evidence |
| `it/legge-ia.md` | Pubblicazione del secondo decreto IA (polizia, responsabilità) |
| `it/fatturazione-elettronica.md` | Rollout nazionale cross-border post-ViDA |
| `de/bdsg-tdddg.md` | Legge tedesca sui dati dei dipendenti (non in vigore) |
| `row/korea-pipa.md` | Entrata in vigore delle sanzioni sul fatturato e dell'emendamento IA |
| `row/brazil-lgpd.md` | Stato del PL 2338/2023 alla Camera |
| `us-states/health-data-laws.md` | Firma del New York HIPA rivisto |
| `us-states/childrens-design-laws.md` | Rinvio al 2027 della legge app store dello Utah |
| `us-states/breach-notification.md` | Tempi della regola finale CIRCIA |
| `us-states/state-ai-laws.md` | Ultimo passo della rulemaking del Colorado (SB 26-189) |
| `eu/general-product-safety.md` | Software standalone come "prodotto" GPSR |
| `eu/eidas2.md` | Dettagli sull'accettazione del wallet da parte di soggetti privati |

Agensi, lato piattaforma: è UNVERIFIED se accetta la versione a tre componenti (`1.0.0`). Nel form usa **`1.0`**; il semver completo resta nel CHANGELOG.

## 5. Passi per pubblicare su Agensi (li fai tu, col tuo account)

1. **Entro il 2026-12-29.** Se carichi più tardi, prima rifai il giro di verifica (MAINTENANCE.md), poi `python3 tools/package.py --release`.
2. agensi.io → **For Creators** → nuovo listing → **upload web** (non dall'agente: 180 file superano il limite di 100).
3. **ZIP:** `dist/vertical-forge-1.0.0.zip`.
4. **Campi:** copiali da `listing/listing.md`. Nessun link esterno nei testi, perché il form li blocca.
   - Name: "Vertical Forge: Regulated Apps from Idea to Signed Release" (58/60)
   - Summary (231/300)
   - Description (sezioni The problem / What it does / What is included / Why… / Where it stops)
   - See it in action (caso bar HACCP Bologna)
   - Compatibility note
   - Limitations, FAQ, Disclaimer
   - Tag e use case
   - Version: `1.0`
5. **Prezzo:** $17.99 una tantum.
6. **Categorie:** Agents & Orchestration (prima, decide la pagina), Legal & Compliance, Frontend & Web Apps.
7. **Screenshot:** i 6 PNG in `listing/screenshots/`, in ordine 01→06.
8. **Logo:** opzionale (512×512). Non l'abbiamo: si può fare dopo, il listing si può modificare senza nuova versione.
9. **Permessi rilevati dallo scan:** controlla che corrispondano alla sezione Permissions del listing (script Python opzionali, solo file del progetto, nessuna rete).
10. **Invia.** Seguono scan, review AI e approvazione umana (poche ore, fino a 48 h). L'obiettivo è 0 check falliti: il preflight locale dà 100/100.
11. **Dopo il go-live (prime 2 settimane):** launch deal a **$14.99 per 7 giorni** (`listing/launch-deal.md`; regole: sconto ≥ 15 %, mai sotto $5, poi 14 giorni di pausa).
12. **Manutenzione:** dopo il caricamento conta la soglia di MAINTENANCE.md: 30 giorni per i file con fasi o date in movimento, 90 per gli altri.
    - `check_freshness.py --today 2026-12-30` segnala 17 file (AI Act, CRA, GDPR, ePrivacy, stati USA…) da ri-verificare a fine dicembre;
    - tutti gli altri vanno ri-verificati entro fine febbraio 2027;
    - il primo aggiornamento (1.1) è previsto per inizio gennaio 2027.
13. **Data chiave già passata:** l'AI Act aveva una data il 2026-12-02 (nuovi divieti, fine del periodo di grazia per l'art. 50(2)). Il file la riporta in una tabella con data assoluta, quindi resta corretto. Va comunque riletta al prossimo giro.

## 6. Repo pubblico

https://github.com/giuliouff-ctrl/vertical-forge: snapshot senza `pack/`, `src/` e `listing/` (D-041), con commit firmati dall'indirizzo noreply. Si aggiorna con `python3 tools/publish_public.py --push`.
