Ho preparato il piano completo in `plan.md` (stessa cartella). Sintesi:

**1. Punto chiave: e' un sistema ad alto rischio.** Lo screening e il ranking di candidati rientra nell'Allegato III, punto 4(a) dell'AI Act. Voi siete il *provider*, i clienti sono i *deployer*. L'esenzione dell'art. 6(3) non vale perche' fate profilazione. L'AI Act si applica anche se non siete stabiliti nell'UE, perche' l'output e' usato in UE.

**2. Tempistiche: da verificare.** Il calendario originale prevedeva il 2 agosto 2026 per gli obblighi high-risk, ma il pacchetto "Digital Omnibus" proponeva un rinvio (fino a fine 2027). Senza accesso web non posso dire se sia stato adottato: lo segno UNVERIFIED. Consiglio di costruire comunque a norma da subito. Gia' in vigore dal feb 2025: divieti (art. 5, niente inferenza di emozioni o tratti sensibili) e alfabetizzazione AI (art. 4).

**3. Cosa dovete costruire (art. 9-15, 17, 43-49, 72-73):** gestione del rischio, governance dei dati e test di bias, documentazione tecnica, log immutabili, istruzioni d'uso per i clienti, supervisione umana reale, accuratezza/robustezza (CV = input non fidato, quindi difese da prompt injection), QMS, valutazione di conformita', marcatura CE e registrazione nel database UE.

**4. GDPR in parallelo:** art. 22 (decide sempre una persona, mai auto-reject), DPIA quasi certamente necessaria, voi come responsabili del trattamento, nessun training sui CV dei clienti, minimizzazione (rimuovere foto, nome, eta', genere, nazionalita' prima dello scoring), LLM con endpoint UE e retention zero.

**5. Diritto del lavoro (lato cliente, ma impatta il prodotto):** Francia (candidati informati sui metodi di valutazione, consultazione del CSE) e Spagna (art. 64.4.d Estatuto de los Trabajadores: informazione ai rappresentanti sugli algoritmi). Citazioni a memoria, UNVERIFIED: da controllare su Legifrance/BOE.

**6. Design del prodotto:** scoring su criteri espliciti e legati al ruolo con evidenza citata dal CV, fasce di ranking invece di punteggi finti-precisi, spiegazione per candidato (art. 86), override con motivazione, test controfattuali di fairness su FR/ES, feature flag attivabile per cliente con accettazione dei doveri da deployer, kit per clienti (informativa candidati FR/ES, nota per rappresentanti dei lavoratori).

**7. Fasi:** 0) decisioni e consulenza legale, 1) fondamenta di compliance, 2) MVP dietro flag, 3) validazione e documentazione Annex IV, 4) conformita' e registrazione, 5) pilota con un cliente FR e uno ES.

**Mi servono da te (non ho inventato risposte):**
1. Siete stabiliti nell'UE? Ci sono clienti enti pubblici?
2. Quale LLM e quale regione di hosting? Che termini su retention/training?
3. Solo ranking, o anche soglie/auto-scarto? (Consiglio: solo ranking.)
4. Avete DPO, DPA/ToS e un legale in FR/ES?
5. Data di lancio target?
6. I CV oggi includono foto o dati sensibili in testo libero?

Nota: e' un piano tecnico-organizzativo, non consulenza legale. Tutte le norme sono citate a memoria senza web e vanno verificate su fonti ufficiali (EUR-Lex, Legifrance, BOE, CNIL, AEPD), idealmente con un avvocato.
