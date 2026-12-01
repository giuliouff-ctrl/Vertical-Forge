Ho preparato una prima bozza del piano: `plan.md` nella cartella outputs. In breve:

**Prodotto.** App mobile per i deputy: creano il caso, registrano ogni reperto, lo fotografano dentro l'app (panoramica, media distanza, dettaglio con scala), e ogni foto viene sigillata con hash SHA-256, orario, GPS, utente e dispositivo. Ogni passaggio (deputy, armadietto, tecnico prove, laboratorio, tribunale) è un evento di custodia firmato. Log append-only con hash concatenati, report PDF con miniature e hash, funzionamento offline con sincronizzazione (in contea ci sono zone senza copertura).

**MVP.** Login con MFA, registrazione caso/reperto con codice a barre o QR, foto solo da camera in-app con originali immutabili, eventi di custodia, ricezione in magazzino prove, report PDF, audit log. Fuori dall'MVP: integrazioni con RMS/CAD, laboratori, prove digitali, AI.

**Punto più delicato: hosting.** Il nostro stack abituale (Firebase e Cloudinary free tier) probabilmente non va bene per uno sceriffo. Mancano garanzie contrattuali, audit e un eventuale accordo in stile CJIS. Va deciso nella discovery con l'IT della contea: cloud approvato, server in sede o regione cloud per enti pubblici. Anche contratto e prezzo vanno ripensati: una contea compra con una procedura propria, quindi la prestazione occasionale probabilmente non basta. Da verificare con il commercialista.

**Legale (tutto UNVERIFIED, confidence bassa, senza accesso web).** Nel piano c'è una tabella con cosa controllare e dove: CJIS Security Policy (FBI/DPS), norme del Code of Criminal Procedure su conservazione prove (ricordo l'art. 38.43, da confermare), retention TSLAC, Public Information Act (Gov't Code cap. 552), Penal Code cap. 37 sulla manomissione di prove, Texas Rules of Evidence 901, TX-RAMP, Bus. & Com. Code cap. 521 sulle violazioni dei dati, e regole d'acquisto della contea. Nessuna di queste è consulenza legale: serve l'avvocato della contea.

**Fasi.** 0) discovery 1-2 settimane; 1) prototipo locale 2-3 settimane; 2) pilota 4 settimane; 3) hardening e consegna.

**Mi servono le tue risposte (bloccanti):**
1. Il cliente ha già una procedura (SOP) e uno schema di numerazione per casi e reperti?
2. Che sistema usano oggi (carta, Excel, RMS)? Serve integrazione?
3. Telefoni: iPhone o Android, della contea o personali, c'è un MDM?
4. Dove possono stare i dati e chi è il referente CJIS/IT?
5. Quanti deputy, casi e foto al mese; connettività sulla scena?
6. Periodi di conservazione e chi può cancellare.
7. Budget, tempi, procedura d'acquisto, chi possiede il codice e fa il supporto dopo la consegna.
8. Serve accesso multi-ente (procura, constable, polizia cittadina)?

Mi fermo qui: prima delle risposte su hosting e SOP non scelgo lo stack né scrivo codice. Nessun fatto legale è stato verificato.
