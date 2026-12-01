# CP3c — Leggi UK, Svizzera, Canada, resto del mondo

- Data: **2026-11-30** · Stato: in attesa di approvazione

## 1. Cosa c'è

| Cartella | File |
|---|---|
| `references/laws/uk/` | 5: uk-gdpr-dpa-duaa, pecr, equality-act, psti, online-safety-act |
| `references/laws/ch/` | 1: nfadp |
| `references/laws/ca/` | 4: pipeda, quebec-law-25, provincial-and-reform-status, accessibility-aca-aoda |
| `references/laws/row/` | 7: brazil-lgpd, australia-privacy-act, japan-appi, singapore-pdpa, india-dpdp, korea-pipa, china-pipl |

Stesso formato di CP3a/CP3b. I file del resto del mondo sono più corti (triage: quando si applica, obblighi chiave, scadenze); la Cina è volutamente breve come chiede il brief.

Pack: 124 file non-SKILL, circa 637k caratteri (budget 190 / 3M).

## 2. Verifiche

| Strumento | Esito |
|---|---|
| `validate_kb.py` | **0 errori**, 99 warning (rimandi a file del CP3d–CP5) |
| `preflight_agensi.py` | **tutto PASS, stima 100/100** |
| `tests/test_tools.py` | **12 test verdi** |

## 3. Tabella di verifica

Controllato il 2026-11-30.

| File | Fonti controllate | Confidenza | Dubbi aperti |
|---|---|---|---|
| uk/uk-gdpr-dpa-duaa | legislation.gov.uk (DUAA, SI 2026/82), ICO | medium | Information Commission dal 2026-09-30 e rinnovo adeguatezza UE: fonti secondarie |
| uk/pecr | legislation.gov.uk, ICO | medium | Portata esatta delle nuove esenzioni cookie (analytics): fonti secondarie |
| uk/equality-act | legislation.gov.uk, GOV.UK | medium | — |
| uk/psti | GOV.UK (OPSS), SI 2023/1007 | high | Riforma della sicurezza prodotti: solo green paper |
| uk/online-safety-act | legislation.gov.uk, Ofcom (registro 2026-07-10) | medium | Tempi della fase tre (trasparenza 2027): fonti secondarie |
| ch/nfadp | Fedlex, FDPIC | high | — |
| ca/pipeda | Justice Laws, OPC, LEGISinfo | high | **Bill C-36**: stadio parlamentare incerto (fonti secondarie) |
| ca/quebec-law-25 | LégisQuébec, CAI | high | Proposte CAI 2026 sulle sanzioni: solo proposte |
| ca/provincial-and-reform-status | OPC, BC Laws, Alberta | medium | Nessuna legge federale sull'IA; modernizzazione PIPA Alberta solo consultazione |
| ca/accessibility-aca-aoda | Justice Laws, Canada Gazette SOR/2025-255, ESDC, Ontario e-Laws | medium | Date di fase del SOR/2025-255 non verificate nel dettaglio |
| row/brazil-lgpd | Planalto, ANPD | medium | Adeguatezza UE (2026-01-26) da fonte secondaria; PL 2338 (IA) **UNVERIFIED** |
| row/australia-privacy-act | Federal Register of Legislation, OAIC | medium | Codice privacy minori e tranche 2: fonti secondarie |
| row/japan-appi | PPC | medium | Legge n. 56/2026: dettagli e tempi (entro 2028) da fonti secondarie |
| row/singapore-pdpa | SSO, PDPC | medium | Modifiche regolamenti 2026 da fonte secondaria |
| row/india-dpdp | MeitY, PIB | medium | Date di fase: le fonti differiscono di un giorno (13/14 maggio 2027) |
| row/korea-pipa | PIPC, law.go.kr | medium | Date di entrata in vigore delle modifiche 2026 **UNVERIFIED** |
| row/china-pipl | CAC | medium | `verified_by: secondary source only`: testi CAC in cinese non letti |

**Limite del metodo.** Come per CP3a/CP3b. Qui pesa di più: per Asia e Brasile i testi ufficiali sono in lingua locale e ho usato soprattutto fonti secondarie, etichettate.

## 4. Novità da sapere

- **UK**: il DUAA è operativo da febbraio 2026: decisioni automatizzate più permesse ma con garanzie, multe PECR al livello GDPR, obbligo di gestire i reclami (giugno 2026), l'ICO diventa Information Commission.
- **Canada**: C-27 è morto; il nuovo **C-36** (giugno 2026) non è ancora legge e non contiene una legge sull'IA.
- **Australia**: dal **10 dicembre 2026** l'informativa privacy deve descrivere le decisioni automatizzate.
- **India**: gli obblighi principali del DPDP partono a **maggio 2027**.
- **Giappone e Corea**: in arrivo sanzioni economiche più alte (Corea fino al 10% del fatturato).
- **Brasile–UE**: adeguatezza reciproca da gennaio 2026.

## 5. Decisioni

Nessuna nuova decisione: valgono D-027…D-030.

## 6. Prossimo passo

**CP3d**: file di settore (forensics, salute, finanza, alimentare, lavoro), cross-cutting (licenze OSS, export control, app store, sicurezza, WCAG, SBOM), `index.md`, `triggers.md`, motore di applicabilità con test.
