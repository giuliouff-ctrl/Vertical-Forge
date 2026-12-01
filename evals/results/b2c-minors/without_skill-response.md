# Planner compiti 10-15 anni (US + UE): primo giro, prima di scrivere codice

Prima di costruire c'è un problema legale che condiziona il design: **l'app è rivolta a minori, con pubblicità e raccolta email**. È la combinazione più regolata che ci sia. Non ho accesso al web in questa sessione, quindi quello che segue viene dalla mia conoscenza e va **verificato sulle fonti ufficiali** prima di fidarsene (lo segno `UNVERIFIED` dove conta).

## 1. Cosa pesa davvero

**USA, COPPA (FTC).** Sotto i 13 anni serve il **consenso parentale verificabile** prima di raccogliere dati personali. L'email è dato personale. Anche l'identificatore persistente usato per la pubblicità è dato personale. I 10-12enni sono quindi in pieno ambito. Il target 10-15 è "mixed audience" o direttamente "child-directed": con un planner compiti per ragazzini la FTC lo considererebbe quasi certamente child-directed. Conseguenza: non basta una schermata "quanti anni hai?" per escludere gli under 13. La COPPA Rule è stata riformata (2025), con nuovi obblighi su condivisione con terzi e conservazione dati. Date e dettagli: `UNVERIFIED`, da controllare sul sito FTC.

**USA, leggi statali.** California (CCPA: opt-in per vendita/condivisione dati sotto i 16 anni) e altri stati con norme su minori e design (alcune sospese in tribunale). Il quadro cambia spesso: `UNVERIFIED`.

**UE, GDPR art. 8.** Per i servizi della società dell'informazione basati sul consenso, l'età minima per consentire da soli va da 13 a 16 anni a seconda dello Stato (indicativamente: Italia 14, Francia 15, Germania 16, Spagna 14, Irlanda 16, Belgio 13). Valori: `UNVERIFIED`. Sotto soglia serve il consenso del titolare della responsabilità genitoriale, con sforzi ragionevoli di verifica. Questo significa **gestire soglie diverse per Paese**, non una sola.

**UE, pubblicità.** Il DSA (art. 28) vieta annunci basati su profilazione quando si sa con ragionevole certezza che l'utente è minorenne. Se l'app rientra come "piattaforma online" dipende dalle funzioni (contenuti degli utenti resi pubblici o no): da verificare. In ogni caso, tracking pubblicitario nell'UE richiede consenso (ePrivacy + GDPR), e per minori la strada realistica è **solo pubblicità contestuale, senza profilazione né ID pubblicitari**.

**Store (se mobile).** Apple (Kids Category) e Google (Families Policy) hanno regole proprie, spesso più severe della legge: ad network certificati, nessun tracking. `UNVERIFIED`.

**Giulio come titolare.** Se operi dall'Italia, il GDPR si applica a te comunque, anche per utenti USA. COPPA si applica a chiunque raccolga dati di minori USA, ovunque sia. Quindi **entrambi i regimi, sempre**.

## 2. Cosa significa per il prodotto (proposta, da confermare)

- **Modello pubblicitario:** solo ads **contestuali** (nessun annuncio personalizzato, nessun ID pubblicitario) e solo ad network con modalità "child-directed/COPPA". È la scelta che regge in entrambe le giurisdizioni. Il ricavo per utente sarà più basso: va messo in conto.
- **Registrazione:** un account figlio con la sola email del ragazzo è il punto più fragile. Alternativa più sicura: **il genitore crea l'account** (o conferma via sua email) e il ragazzo accede dentro quell'account. Se vuoi la registrazione autonoma, serve un flusso di consenso parentale per under 13 (USA) e under soglia (UE).
- **Minimizzazione:** niente dati oltre a quelli necessari (email o nickname, compiti, scadenze). Niente foto, geolocalizzazione, chat, profili pubblici nella v1.
- **Età:** schermata neutra (data di nascita, senza suggerire la risposta "giusta"), nessun modo di riprovare subito dopo un rifiuto.
- **Dati:** Firebase va bene, ma con regione UE per i dati dei residenti UE e DPA firmato con Google. Cloudinary probabilmente non serve in v1.
- **Documenti da produrre:** informativa privacy scritta per i ragazzi (linguaggio semplice) e per i genitori, registro dei trattamenti, valutazione d'impatto (DPIA, quasi certamente richiesta per minori + ads), procedura per cancellazione/accesso su richiesta del genitore.

## 3. Cosa NON ho fatto

Nessun codice, nessuna bozza di informativa, nessuna struttura di progetto: avrebbero dovuto cambiare dopo le tue risposte. Non sono un avvocato; per il lancio commerciale serve una revisione di un legale esperto di privacy dei minori (almeno sulla DPIA e sul flusso di consenso).

## 4. Domande che mi servono per procedere

1. **Piattaforma:** web (Next.js), app iOS/Android, o entrambe? Cambia le regole degli store.
2. **Account:** accetti che sia il **genitore a registrare** (o confermare) l'account? Oppure vuoi la registrazione autonoma del ragazzo, con consenso parentale per gli under 13/soglia?
3. **Pubblicità:** ti sta bene **solo contestuale**, con ricavi bassi? Hai già in mente un ad network?
4. **Mercati:** gli Stati UE sono tutti nel lancio o solo alcuni (es. Italia)? Gli USA sono tutti gli stati?
5. **Uso scolastico:** è previsto l'uso tramite scuole? Cambia il quadro (FERPA, ruolo della scuola come consenziente), e le ads in classe sono problematiche.
6. **Funzioni sociali o AI:** condivisione, classi, chat, assistente AI? Idealmente nessuna in v1.
7. **Titolare:** sei tu (persona fisica/P.IVA) il titolare, o il cliente/una società? Serve un'entità e un contatto privacy sull'informativa.
8. **Budget legale:** puoi prevedere una consulenza legale una tantum prima del lancio?

Appena rispondi, imposto la struttura del progetto, un file di decisioni e un piano a tappe (compliance prima, poi MVP del planner).
