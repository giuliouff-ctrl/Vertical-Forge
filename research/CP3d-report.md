# CP3d — Settori, cross-cutting, indice e motore di applicabilità

- Data: **2026-11-30** · Stato: in attesa di approvazione

## 1. Cosa c'è

| Voce | File |
|---|---|
| `references/laws/sectors/` | 26: forensics (6), salute (7), finanza (6), alimentare (2), lavoro (4), + albero decisionale dispositivo medico |
| `references/laws/cross-cutting/` | 9: oss-licensing, export-control, app-store-apple/google-play/microsoft, security-standards-owasp/frameworks, accessibility-wcag-mapping, sbom-expectations |
| `references/laws/index.md` | Indice generato dei 78 file di legge (stato, confidenza, data verifica, regola) |
| `references/laws/triggers.md` | Tabella generata: trigger → domanda → file che lo usano |
| `tools/laws_index.py` | Compila i metadati → `src/laws-index.json` + i due file sopra; `--check` |
| `tools/applicability_core.py` | Motore: applicable / possibly applicable / not applicable, con motivi e trigger da chiarire |

Il motore è in `tools/` (D-031): al CP4 `build_embedded.py` lo copia, con l'indice, dentro `scripts/applicability.py`, che gira da solo come richiede Agensi (D-008).

## 2. Verifiche

| Strumento | Esito |
|---|---|
| `validate_kb.py` | **0 errori**, 27 warning (solo rimandi agli script del CP4); ora controlla anche che l'indice sia aggiornato |
| `preflight_agensi.py` | **tutto PASS, stima 100/100** |
| `tests/test_tools.py` | **18 test verdi** (6 nuovi: regole any/all/none, unknown, motivi, profilo FieldSafe reale, indice sincronizzato) |

Test con profilo FieldSafe (app ispezioni UE): GDPR e D.Lgs. 81/2008 → applicabili; AI Act → "possibly" (IA = unknown); HIPAA e COPPA → non applicabili.

Pack: **160 file** non-SKILL (budget 190), circa 813k caratteri (budget 3M). Margine file stretto: CP4 e CP5 ne aggiungono circa 15.

## 3. Tabella di verifica

Controllato il 2026-11-30. Standard (ISO, IEC, NFPA, PCI, OWASP, NIST): solo ambito e rimandi, nessun testo riprodotto (D-032).

| File | Fonti controllate | Confidenza | Dubbi aperti |
|---|---|---|---|
| forensics-digital-evidence-principles | CoE Budapest, EUR-Lex 2023/1543, Commissione | medium | Obblighi provider e-Evidence: fonti secondarie |
| forensics-iso-forensics-and-17025-scope | Catalogo ISO | medium | — |
| forensics-nfpa-921-1033-scope | NFPA (TIA 24-2), NIST OSAC | medium | **NFPA 1033 nuova edizione UNVERIFIED** (2022 ultima confermata) |
| forensics-us-evidence-admissibility | uscourts.gov | medium | **FRE 707** contestata, approvazione finale non confermata |
| forensics-cjis | FBI CJIS, Texas DPS | medium | Fine zero-cycle 2027-09-30: fonte secondaria |
| forensics-eu-it-criminal-procedure-and-led | EUR-Lex 2016/680, Normattiva (D.Lgs. 51/2018, L. 48/2008) | medium | Attuazione italiana e-Evidence **UNVERIFIED** |
| health-eu-mdr-mdcg | EUR-Lex 2017/745, Commissione MDCG | medium | Revisione MDR (COM(2025)1023) in corso; MDCG 2019-11 rev.1: fonte secondaria |
| health-iec-62304-family-scope | ISO, IEC | medium | IEC 62304 ed. 2 **UNVERIFIED** |
| health-fda-samd-cds | FDA | medium | Contenuto guide CDS/wellness 2026: fonti secondarie; data QMSR da confermare |
| health-hipaa | HHS, eCFR | high | Security Rule finale slittata a luglio 2027 (fonte secondaria); Privacy Rule 2026 **UNVERIFIED** |
| health-ehds | EUR-Lex 2025/327, Commissione | medium | Associazione obblighi → fasi da leggere nell'art. 105 |
| health-medical-device-decision-tree | MDCG, FDA | medium | Sintesi semplificata, non sostituisce le guide |
| health-21-cfr-part-11 | eCFR, FDA | high | — |
| finance-dora | EUR-Lex, EBA | high | — |
| finance-psd2-psd3-psr | EUR-Lex, Consiglio | medium | **PSD3/PSR**: pubblicazione in GU e periodi di applicazione non confermati |
| finance-pci-dss-scope | PCI SSC | high | — |
| finance-glba | eCFR, FTC | high | — |
| finance-sox | SEC, PCAOB | medium | — |
| finance-aml | EUR-Lex 2024/1624, Commissione, FinCEN | medium | — |
| food-eu-food-law-haccp | EUR-Lex 178/2002, 852/2004, 2021/382 | high | — |
| food-fsma-food-traceability | FDA, Federal Register | medium | Regola finale di proroga non confermata; enforcement bloccato fino al 2028-07-20 per legge di bilancio (CRS) |
| work-eu-osh-framework | EUR-Lex, EU-OSHA | high | — |
| work-it-dlgs-81-2008 | Normattiva, INL, INAIL | medium | Modifiche 2025–2026 da rileggere su Normattiva |
| work-osha-recordkeeping | eCFR, OSHA | high | — |
| work-uk-hse-riddor | legislation.gov.uk, HSE | high | — |
| cross-cutting (9 file) | OSI, SPDX, BIS, eCFR, EUR-Lex, Apple, Google, Microsoft, OWASP, NIST, CISA, W3C | medium/high | Date ASVS 5.0 e Top 10:2025 da fonti secondarie; revisione SSDF **UNVERIFIED**; EN 301 549 V4.1.1 da fonte secondaria |

**Correzioni fatte in revisione:** tolto un URL Google Play non verificato (sostituito con il Policy Center), tolte date OWASP non certe, tolti numeri di sezione delle policy Microsoft non verificati (D-032).

## 4. Novità da sapere

- **e-Evidence UE** applicabile dal **2026-08-18**: provider cloud possono ricevere ordini di produzione (10 giorni, 8 ore in urgenza).
- **FDA**: guide CDS e wellness riviste il 6/1/2026, più permissive.
- **HIPAA**: nuova Security Rule rinviata almeno a luglio 2027.
- **MDR**: proposta di revisione (dic. 2025) tocca la classificazione del software (Rule 11).
- **PSD3/PSR**: testo concordato, applicazione prevista circa nel 2028.
- **FSMA 204**: tracciabilità alimentare obbligatoria dal **2028-07-20**.
- **Google Play**: API 36 obbligatoria per nuove app e aggiornamenti dal 2026-08-31.

## 5. Decisioni

D-031 (motore e indice generati, sincronizzazione verificata), D-032 (file sugli standard: solo ambito; niente numeri o date non verificati).

## 6. Prossimo passo

**CP4**: script per l'acquirente (forge_init, forge_status, applicability, dod_check, traceability_check, check_freshness), `build_embedded.py`, `package.py`, test, extras Claude Code. Attenzione al budget file (160/190).
