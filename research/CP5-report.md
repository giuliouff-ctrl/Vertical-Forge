# CP5 — Report (evals + showcase FieldSafe)

Data: 2026-11-30 · Commit lavoro: `c364b16` · Stato: chiuso, CP6 avviato su istruzione di Giulio ("dammi tutto per far partire i 4 agenti").

## 1. Eval con e senza skill (`evals/`)

12 prompt, 59 asserzioni, stesso modello (Sonnet) nei due bracci, una esecuzione per configurazione. Grading programmatico (`evals/grade.py`), viewer `evals/results/review.html`.

| Metrica | Con skill | Senza | Delta |
|---|---|---|---|
| Tutte le asserzioni | 100 % (59/59) | 68 % (39/59) | +32 pt |
| Solo contenuto | 100 % (42/42) | 86 % (36/42) | +14 pt |
| Artefatti di processo | 100 % (17/17) | 18 % (3/17) | +82 pt |
| Token medi | 102.798 | 68.552 | +50 % |
| Tempo medio | 87,5 s | 49,3 s | +38 s |

- Casi non discriminanti: medical-adjacent, resume-from-state, should-not-trigger (il modello base li sa già fare).
- Confondente: il `CLAUDE.md` globale chiede l'italiano, i baseline rispondevano in italiano. Regex rese bilingui EN/IT dopo il primo grading (documentato in RESULTS.md).
- Limiti: una sola esecuzione per braccio, niente varianza per singola eval.
- Lacune di copertura emerse: nessuna scheda Germania/Francia/Spagna; nessuna scheda fatturazione elettronica italiana. → affidate all'agente A2 nel CP6.

## 2. Showcase FieldSafe (`showcase-app/`, fuori upload)

- PWA vanilla JS offline, 4 lingue (en/it/de/es), dati cifrati AES-GCM in IndexedDB, firme, hash del record, guida alla denuncia infortuni (OSHA/RIDDOR/INAIL come supporto decisionale), indici TRC/DART.
- 23 test node verdi, copertura righe dominio 100 %, traceability check senza problemi.
- Verificata nel browser: ispezione → rilievo "high" → due firme → chiusura con hash verificato; offline con server spento; IndexedDB contiene solo testo cifrato.
- DoD MVP: 19 pass, 1 conferma mancante (DOD-MVP-OPS-001 ripristino backup non provato nel browser), 1 evidenza mancante (DOD-MVP-REL-002 build firmata: c'è solo il template CI, serve il tuo keystore).
- Gate G1/G2 approvati dall'autore del pack nel ruolo di product owner simulato, dichiarato nei file (D-037).
- Nel pack: `showcase/` con 4 file (SHOWCASE, estratto matrice, report DoD MVP, estratto DPIA).

## 3. Correzioni al pack nate da eval e showcase

| Trovato da | Problema | Correzione |
|---|---|---|
| eval detailed-brief | `dod_check.py` leggeva 1 carattere per sezione `### CALC` | `sections()` corretto + test di regressione |
| showcase | "Known gaps" non riconosceva titoli numerati | pattern `(?mi)^##+\s+(\d+\.\s+)?Known gaps` |
| showcase | NFR provati da evidenze (coverage, audit) bocciati | regola NFR+evidenza in `traceability_lib` e `traceability.md` |
| eval us-law-enforcement, audit, showcase | NFPA/ISO forense selezionati per app non forensi | nuovo trigger `forensic_investigation` + domanda nel questionario |
| showcase | albero "dispositivo medico" scattava per registri infortuni | `applies_when` ristretto a claim medici / clienti sanitari |

## 4. Stato verifiche

- `validate_kb`: 0 errori, 0 warning · preflight 100/100 · test Python e node verdi.
- `package --dry-run`: 175 file (6 SKILL.md), 984.053 caratteri (budget 190 file / 3M).
- Schede di legge: `last_verified` 2026-11-29/30 → valide per il packaging fino al 2026-12-29.

## 5. Aperti (passano al CP6)

1. Build Android firmata: richiede il tuo keystore nella CI (resta "needs evidence", dichiarato).
2. Ripristino backup FieldSafe nel browser, passata accessibilità, revisione stringhe de/es → agente A4.
3. Test con un agente non-Claude (§16): nessuno installato su questo Mac → A4 ti chiede se installare Gemini CLI, altrimenti "non testato".
4. Conferma nome A ("Vertical Forge: Regulated Apps from Idea to Signed Release") prima di finalizzare il listing.
5. Assunzione A-003 dello showcase (firma elettronica semplice sufficiente) da confermare con un revisore legale per Paese (`docs/expert-review.md`).
