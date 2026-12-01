# CP3a — Leggi UE e Italia

- Data: **2026-11-29** · Stato: in attesa di approvazione

## 1. Cosa c'è

| Voce | File |
|---|---|
| `references/laws/README.md` | Formato dei file, marcatori (UNVERIFIED, *secondary source*, proposte), freschezza 90/30 giorni, disclaimer, istruzioni d'uso |
| `references/laws/eu/` | 12: gdpr, eprivacy, ai-act, cyber-resilience-act, product-liability-directive, accessibility-act-en301549, nis2, eidas2, data-act, digital-services-act, digital-content-and-consumer-rights, general-product-safety |
| `references/laws/it/` | 4: codice-privacy-garante, legge-ia, legge-stanca-agid, cad |

Ogni file ha il blocco metadati e le 11 sezioni. `key_dates` e `applies_when` sono in JSON su una riga, così gli script del CP4 li leggono senza un parser YAML (D-027). I recepimenti italiani delle norme UE stanno nel file UE della norma (D-028).

Pack: 96 file non-SKILL, circa 464k caratteri (budget 190 file / 3M).

## 2. Verifiche

| Strumento | Esito |
|---|---|
| `validate_kb.py` | **0 errori**, 109 warning, tutti rimandi a file pianificati per CP3b–CP5 |
| `preflight_agensi.py` | **0 fail, 0 warning, stima 100/100** |
| `tests/test_tools.py` | **12 test verdi**. I 2 nuovi controllano che metadati sbagliati vengano rifiutati: id, enum, URL, date, trigger sconosciuti |

## 3. Tabella di verifica

Ho controllato tutto il 2026-11-29.

| File | Fonti controllate | Confidenza | Dubbi aperti |
|---|---|---|---|
| eu/gdpr | EUR-Lex 2016/679 e 2025/2518, EDPB | high | Omnibus: mandato del Consiglio del 2026-10-21 (fonte secondaria); il Parlamento non ha ancora una posizione |
| eu/eprivacy | EUR-Lex 2002/58, EDPB Linee guida 2/2023, programma di lavoro della Commissione 2025 | high | Omnibus e Digital Fairness Act: solo fonti secondarie |
| eu/ai-act | EUR-Lex 2024/1689 e **2026/1744** (Omnibus IA: GU del 2026-07-24, in vigore dal 2026-07-27), OEIL | medium | Proroga a 2026-12-02 per la marcatura dei contenuti generati (Art. 50(2)) solo da fonti secondarie; nuovo testo dell'Art. 4 da rileggere |
| eu/cyber-resilience-act | EUR-Lex 2024/2847, pagina CRA della Commissione, ENISA SRP, L. 36/2026 | high | Decreto italiano: approvato in esame preliminare il 2026-10-02 (fonte secondaria), non ancora in GU |
| eu/product-liability-directive | EUR-Lex 2024/2853, dossier Camera AG 434 | medium | **D.Lgs. 211/2026** (GU n. 272 del 2026-11-21) confermato solo da stampa giuridica; termini di prescrizione da confermare sul testo |
| eu/accessibility-act-en301549 | EUR-Lex 2019/882, 2016/2102, 2021/1339; AgID | medium | EN 301 549 V4.1.1 (2026-09-02) e citazione in GU attesa a dicembre 2026: fonti secondarie; nessuna norma armonizzata citata per l'EAA |
| eu/nis2 | EUR-Lex 2022/2555, Normattiva D.Lgs. 138/2024, ACN, OEIL 2026/0012(COD) | medium | Scadenze ACN 2026 per le misure di sicurezza: le fonti secondarie divergono |
| eu/eidas2 | EUR-Lex 910/2014 e 2024/1183, pagine EUDI Wallet, trust list UE | medium | Wallet entro il 2026-12-24 (fonte secondaria); obbligo di accettazione per i privati **UNVERIFIED** |
| eu/data-act | EUR-Lex 2023/2854, FAQ della Commissione | medium | Omnibus (esenzioni cloud per PMI) ancora in negoziazione |
| eu/digital-services-act | EUR-Lex 2022/2065, Commissione, AGCOM | high | — |
| eu/digital-content-and-consumer-rights | EUR-Lex 2019/770, 2011/83, 2023/2673, 2019/2161; Normattiva D.Lgs. 209/2025 | high | Digital Fairness Act (proposta del 2026-11-11): solo fonti secondarie |
| eu/general-product-safety | EUR-Lex 2023/988, Normattiva D.Lgs. 78/2026, MIMIT | medium | Se un'app standalone sia un "prodotto" GPSR: **UNVERIFIED**; importi delle sanzioni IT (art. 112) da leggere |
| it/codice-privacy-garante | Normattiva, testo coordinato del Garante, provv. 231/2021 (cookie), provv. 284/2026 (pixel email) | medium | Il Codice cambia spesso: rileggere il testo coordinato prima di citare un articolo |
| it/legge-ia | Normattiva L. 132/2025 | medium | **D.Lgs. 179/2026** (in vigore dal 2026-10-23) solo da fonti secondarie; secondo decreto (polizia, responsabilità) **UNVERIFIED** |
| it/legge-stanca-agid | Normattiva L. 4/2004 e D.Lgs. 82/2022, AgID (scadenza del 23/9, linee guida EAA in GU del 2026-03-24) | medium | Sanzioni D.Lgs. 82/2022 (5.000–40.000 €) solo da fonte secondaria |
| it/cad | Normattiva D.Lgs. 82/2005, linee guida AgID, ACN cloud | medium | Nessuna modifica 2026 rilevante trovata; aggiornamento delle linee guida documentali a eIDAS 2 in corso (fonte secondaria) |

**Limite del metodo.** Le verifiche sono ricerche web puntate su EUR-Lex, Normattiva, Gazzetta Ufficiale, Garante, AgID, ENISA e ACN. I numeri degli articoli delle norme consolidate (GDPR, AI Act, CRA, DSA, CRD/DCD, NIS2) li ho scritti solo dove sono sicuro; dove non lo ero ho rimandato al testo ufficiale. I fatti trovati solo su fonti secondarie hanno l'etichetta *(secondary source)*.

## 4. Novità da sapere (dopo l'estate 2026)

- **AI Act**: obblighi per l'alto rischio rinviati al 2027-12-02 (Allegato III) e al 2028-08-02 (Allegato I). Trasparenza (Art. 50), divieti e alfabetizzazione IA **non** sono rinviati.
- **CRA**: l'obbligo di segnalare le vulnerabilità sfruttate è attivo dal 2026-09-11, anche per i prodotti già sul mercato.
- **PLD**: dal 2026-12-09 il software è un "prodotto" con responsabilità oggettiva. In Italia l'ha recepita il D.Lgs. 211/2026.
- **Pulsante di recesso** obbligatorio online dal 2026-06-19 (in Italia art. 54-bis del Codice del consumo).
- **Data Act**: obbligo di accesso ai dati by design dal 2026-09-12 per i prodotti connessi.
- **Garante**: per i pixel di tracciamento nelle email serve il consenso (provv. 17/4/2026).

## 5. Decisioni

D-027 (formato dei metadati), D-028 (recepimenti italiani nei file UE), D-029 (etichetta per le fonti secondarie).

## 6. Prossimo passo

**CP3b**: leggi USA federali (FTC Act §5, COPPA, ADA/508, ESIGN/UETA) e statali (CCPA/CPRA, confronto delle leggi privacy statali, leggi IA, minori, biometria, dati sanitari, data breach), con tabella di verifica.
