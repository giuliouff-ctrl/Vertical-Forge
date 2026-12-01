# Audit di Site Check v0.4.2 per la vendita in Italia e Spagna

Ho letto tutto il codice (5 file, circa 50 righe di logica). Per ora non ho modificato nulla.

**Conclusione: così com'è non è vendibile come MVP a clienti B2B in Italia e Spagna.** I problemi più gravi riguardano privacy e dati sanitari, non le funzionalità. Gli altri sono tecnici. L'app ha 3 clienti pilota, quindi alcuni problemi riguardano già dati reali.

Limite dell'audit: non avevo accesso al web. I riferimenti normativi qui sotto vengono dalla mia conoscenza generale e **non sono verificati** su fonti ufficiali. Prima di agire vanno controllati e, per i punti 1 e 2, confermati da un consulente privacy o giuslavorista.

## Bloccanti (da risolvere prima di vendere)

### 1. Dati sugli infortuni = dati sanitari (GDPR art. 9)
- **Dove:** `workers[].injured` in `src/app.js`, più nome e ruolo dei lavoratori.
- **Problema:** nome più infortunio è quasi certamente una categoria particolare di dati. Servono base giuridica, informativa, minimizzazione e probabilmente una DPIA.
- **Mancano:** informativa, DPA (accordo con il cliente sui ruoli titolare/responsabile), registro dei trattamenti, politica di conservazione e cancellazione.
- **Cosa non so:** chi sia il titolare tra voi e il cliente. Va deciso e messo per iscritto.

### 2. Tracciamento della posizione degli ispettori
- **Dove:** `trackInspectorLocation` invia la posizione ogni 5 minuti.
- **Problema:** è monitoraggio dei lavoratori, soggetto a regole giuslavoristiche. In Italia sono rilevanti l'art. 4 dello Statuto dei Lavoratori (accordo sindacale o autorizzazione) e il Garante. In Spagna sono rilevanti LOPDGDD art. 90 e l'obbligo di informare i lavoratori.
- **Da verificare:** se serve davvero. `saveInspection` registra già lat/lon al salvataggio, e questo basta a provare la presenza in cantiere.
- **Proposta:** rimuovere il tracciamento continuo dall'MVP.

### 3. Dati personali inviati a Google e Sentry senza consenso
- **Analytics:** `logEvent` invia nome ispettore, cantiere e coordinate a Firebase Analytics. Un analytics con identificativi personali richiede consenso e trasferimento extra-UE regolato. Non c'è banner né gestione del consenso (ePrivacy/Garante in Italia, AEPD in Spagna).
- **Sentry:** `sendDefaultPii: true` invia IP e altri dati personali a Sentry. Va messo a `false`, con scrubbing dei dati.
- **Fornitori:** servono DPA con Google e Sentry. Anche la scelta della regione dei dati va documentata.

### 4. XSS nel report
- **Dove:** `src/report.js` inserisce `siteName`, `w.name`, `w.role` e `inspectorName` nell'HTML senza escape.
- **Rischio:** un nome tipo `<img onerror=...>` esegue codice nel report del cliente. È il documento che si consegna ai clienti.
- **Correzione:** escape dei campi, o costruzione del DOM con `textContent`.

### 5. Perdita silenziosa di dati
- **Dove:** `saveInspection` in `src/app.js`.
- **Geolocalizzazione:** il salvataggio avviene solo dentro la callback di `getCurrentPosition`. Se il permesso viene negato, o il GPS non c'è o va in timeout, l'ispezione non viene salvata e non compare nessun errore. Manca la callback di errore.
- **localStorage:** `localStorage` ha circa 5 MB e le foto sono data URL. Con poche foto `setItem` lancia un'eccezione e l'ispezione si perde. Serve IndexedDB, e una gestione di quota ed errori.
- **Offline-first:** non c'è alcuna sincronizzazione con un backend. I dati restano nel browser del telefono, quindi basta cancellare i dati del sito o cambiare telefono per perderli. Per un documento di sicurezza è inaccettabile.

### 6. Nessuna autenticazione né controllo accessi
- Nel codice non c'è login, né separazione per azienda o per ruolo.
- Firebase è importato ma non usato per Auth o Firestore. Mancano anche le regole di sicurezza.
- Senza multi-tenant, due clienti non possono usare l'app in modo isolato.

### 7. Valore legale del report e della firma
- **Firma:** "firmato" significa solo scrivere il nome. Non c'è timestamp affidabile, né hash o sigillo di integrità. Le foto e i dati sono modificabili dopo il fatto. Come prova in un contenzioso o in un'ispezione vale poco.
- **Documenti attesi dal cliente:** non so quali verbali o moduli i clienti pilota debbano produrre. In Italia il quadro è D.Lgs. 81/2008 (verbali di coordinamento, POS/PSC). In Spagna è Ley 31/1995 e RD 1627/1997 (libro de incidencias). Va chiarito con i pilota cosa sostituisce l'app e cosa no.
- **Posizionamento:** se l'app non produce documenti con valore legale, dichiaratelo nel prodotto.

## Importanti

### 8. Indicatori di sicurezza da validare
- **`incidentRate`:** usa 200.000 ore come base, convenzione OSHA statunitense (100 lavoratori per un anno). In Italia e in UE si usano di norma indici diversi (per esempio quelli INAIL e Eurostat, con base 1.000.000 di ore o per 100.000 lavoratori). "Recordable cases" è un concetto OSHA.
- **Divisione per zero:** `hoursWorked = 0` restituisce `Infinity` o `NaN`.
- **`riskScore`:** pesi decisi dal fondatore, senza fonte né validazione. Il fattore 2,5 e il tetto a 100 sono arbitrari. Un punteggio mostrato al cliente può creare responsabilità se sottostima il rischio.
- **Proposta:** documentare il metodo, mostrarlo come "indicativo" con disclaimer, e farlo validare da un tecnico della sicurezza (RSPP/técnico PRL).

### 9. Localizzazione assente
- Tutto è in inglese: report, valori ("yes"/"no") e probabilmente la UI.
- Servono italiano e spagnolo, formati di data e numero locali, e termini normativi corretti per paese (per esempio RSPP, CSE, PSC, POS in Italia e coordinador de seguridad in Spagna).
- La struttura dati è piatta e non distingue le figure di sicurezza dei due paesi.

### 10. Non è davvero una PWA e non è testata
- **PWA:** non ci sono manifest né service worker nei file presenti, quindi "offline-first" nel README non è verificabile.
- **Build:** il codice importa `firebase/app` come modulo "bare", ma lo script `start` è `npx serve .`, che non risolve i moduli. Serve un bundler o un import map.
- **Test:** `npm test` esiste ma non ci sono test.
- **Chiavi di configurazione:** le chiavi sono segnaposto (`YOUR_FIREBASE_KEY`, `YOUR_SENTRY_DSN`), quindi la configurazione reale vive altrove. Va gestita per ambiente.
- **Versioni:** dipendenze con `^` e nessun lockfile nel folder.
- **Assenti:** CI, README operativo, licenza.

## Lato commerciale e operativo (fuori dal codice)
- **Contratto e privacy:** termini di servizio, informativa privacy, DPA, SLA e limitazione di responsabilità. L'app tocca la sicurezza sul lavoro, quindi valutate l'assicurazione professionale.
- **Procedure:** gestione dei data breach (notifica entro 72 ore), diritti degli interessati (accesso, cancellazione) e conservazione dei dati.
- **Fatturazione:** fatturazione elettronica in Italia e IVA UE per la Spagna.
- **Pilota:** verificate come stanno già trattando i dati i 3 clienti pilota. Se gli ispettori sono già tracciati, il problema esiste oggi.

## Ordine di lavoro proposto
1. Decisioni: ruoli privacy, tracciamento sì/no, quali documenti il report deve sostituire.
2. Correzioni rapide: escape XSS, `sendDefaultPii: false`, errori di salvataggio, tracciamento rimosso.
3. Backend con autenticazione e multi-tenant (Firebase Auth e Firestore, coerente con il vostro stack), più sincronizzazione offline.
4. Consenso analytics (o eliminazione di Analytics), informativa e DPA.
5. Localizzazione it/es, report con integrità (hash e timestamp), indicatori validati.
6. Test, manifest e service worker, build, CI.

## Domande per voi
- Chi è titolare dei dati: l'impresa cliente o voi?
- Il tracciamento di posizione è richiesto da un cliente, o si può togliere?
- Quali documenti formali devono sostituire i report nei due paesi?
- Dove sono il resto dell'app (UI) e il backend? Nel folder ci sono solo 3 moduli.
- Volete che applichi le correzioni rapide del punto 2?
