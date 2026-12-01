# CP3b — Leggi USA (federali e statali)

- Data: **2026-11-29** · Stato: in attesa di approvazione

## 1. Cosa c'è

| Cartella | File |
|---|---|
| `references/laws/us-federal/` | 4: ftc-act-section-5, coppa, ada-section-508, esign-ueta |
| `references/laws/us-states/` | 7: ccpa-cpra, state-privacy-comparison, state-ai-laws, childrens-design-laws, biometric-laws, health-data-laws, breach-notification |

Stesso formato del CP3a (metadati + 11 sezioni). HIPAA, GLBA, 21 CFR Part 11 e Federal Rules of Evidence restano nei file di settore del CP3d; qui solo rimandi (D-030).

Pack: 107 file non-SKILL, circa 558k caratteri (budget 190 file / 3M).

## 2. Verifiche

| Strumento | Esito |
|---|---|
| `validate_kb.py` | **0 errori**, 111 warning, tutti rimandi a file pianificati per CP3c–CP5 |
| `preflight_agensi.py` | **tutto PASS, stima 100/100** |
| `tests/test_tools.py` | **12 test verdi** |

## 3. Tabella di verifica

Ho controllato tutto il 2026-11-29.

| File | Fonti controllate | Confidenza | Dubbi aperti |
|---|---|---|---|
| us-federal/ftc-act-section-5 | FTC legal library e pagina AI, eCFR (Part 318, 465), Federal Register (policy statement IA 2026-07-07) | medium | Nuova rulemaking "click-to-cancel" (ANPRM 2026-01-30) e revoca ordine Rytr: solo fonti secondarie |
| us-federal/coppa | eCFR Part 312, Federal Register 2025-04-22, FTC | high | — |
| us-federal/ada-section-508 | ADA.gov, Federal Register IFR 2026-04-20, Access Board, Section508.gov | medium | DOJ annuncia ulteriore revisione delle regole digitali |
| us-federal/esign-ueta | U.S. Code cap. 96, Uniform Law Commission, Washington SB 6028 | high | Adozione UETA in Illinois (2021) da fonte secondaria |
| us-states/ccpa-cpra | CalPrivacy (regolamenti, soglie CPI, AB 566), California Civil Code | medium | Data ADMT: 2027-01-01 (alcune fonti dicono più tardi); DROP 2026-08-01 da fonte secondaria |
| us-states/state-privacy-comparison | NCSL, Virginia Code, Colorado AG | medium | **Tutte le righe da tracker secondari**; i tracker non concordano sul numero di stati (19–24); Oklahoma, Louisiana, Alabama, Vermont: dettagli "Check statute" |
| us-states/state-ai-laws | Colorado General Assembly SB 26-189, Colorado AG, Texas HB 149, California leginfo, NYC DCWP | medium | Regole AG Colorado adottate il 2026-11-19? **UNVERIFIED**; EO 14365 e task force DOJ da fonti secondarie |
| us-states/childrens-design-laws | California leginfo AB 2273, FPF | medium | Tutto lo stato delle cause da fonti secondarie; data Utah 2027 **UNVERIFIED** |
| us-states/biometric-laws | ILGA (BIPA), Texas Statutes, RCW 19.375, Colorado AG | medium | Emendamenti BIPA 2025–2026 non confermati |
| us-states/health-data-laws | RCW 19.373, Washington AG, NY Senate S9269 | medium | Firma della legge di New York **UNVERIFIED**; Nevada e Connecticut da fonti secondarie |
| us-states/breach-notification | California Civil Code 1798.82, California AG, NCSL | medium | Scadenze degli altri stati da tabelle secondarie; regola CIRCIA **UNVERIFIED** |

**Limite del metodo.** Come al CP3a: ricerche web puntate su fonti ufficiali, non lettura integrale. Negli USA molti dettagli (soglie per stato, cause in corso) li ho trovati solo su tracker e studi legali: sono etichettati *(secondary source)* e i file con stato "pending" o "partially applicable" vanno riverificati ogni 30 giorni.

## 4. Novità da sapere

- **Colorado AI Act sostituito**: SB 26-189 (firmato 2026-05-14) abroga la legge del 2024. Nuova data **2027-01-01**, obblighi più leggeri (spiegazione dopo decisione negativa, correzione dati, revisione umana). Le guide che citano il 2026-06-30 sono superate.
- **ADA Title II**: scadenze spostate di un anno, a **2027-04-26** e **2028-04-26**.
- **COPPA**: dal 2026-04-22 servono consenso separato per cedere dati a terzi, programma di sicurezza scritto e politica di conservazione pubblicata.
- **California**: notifica data breach entro **30 giorni** dal 2026-01-01; regole su ADMT, risk assessment e audit di sicurezza in vigore dal 2026-01-01, con scadenze graduali fino al 2030.
- **Leggi sui minori**: Texas App Store Act in vigore (injunction sospesa a maggio 2026); California AADC in parte applicabile dopo la sentenza del Nono Circuito.
- **Federale**: l'EO 14365 spinge contro le leggi IA statali, ma nessuna legge federale le ha ancora sostituite.

## 5. Decisioni

D-030: file multi-stato con etichette di fonte secondaria e "Check statute" dove mancano i dettagli; leggi federali di settore restano nel CP3d.

## 6. Prossimo passo

**CP3c**: UK (UK GDPR/DPA/DUAA, PECR, Equality Act, PSTI, Online Safety Act), Svizzera (nFADP), Canada (PIPEDA, Quebec Law 25, provinciali e riforma, ACA/AODA), resto del mondo (Brasile, Australia, Giappone, Singapore, India, Corea, Cina), con tabella di verifica.
