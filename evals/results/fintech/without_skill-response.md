Ho scritto un piano dell'MVP in `MVP-plan.md`, nella cartella outputs di questa prova. Non c'era accesso al web, quindi norme, commissioni e limiti del provider vengono dalla memoria. Nel file sono marcati `[VERIFY]` e vanno controllati prima di fidarsene.

**Il punto critico: "teniamo noi i soldi"**
- Se la tua società incassa le carte sul proprio conto e le rilascia dopo, probabilmente stai prestando un servizio di pagamento regolamentato (PSD2, D.Lgs. 11/2010, Banca d'Italia). Servirebbe una licenza.
- Soluzione per l'MVP: i fondi non passano mai da te. Li tiene un provider autorizzato e tu gli mandi solo istruzioni. Propongo Stripe Connect (Express, "separate charges and transfers"), con Mangopay come alternativa.
- Rischio da chiarire subito: il provider potrebbe porre limiti alla durata della custodia o non ammettere questo uso. Serve una conferma scritta prima di costruire.
- Questa parte non è gratis: le commissioni per transazione sono inevitabili.

**Flusso**
1. Il freelancer si registra, completa l'onboarding KYC e il profilo fiscale.
2. Crea una richiesta di pagamento e il cliente la riceve con un link.
3. Il cliente paga con carta e lo stato diventa "Finanziato".
4. Il freelancer lavora e segna "Consegnato".
5. Il cliente ha una finestra di revisione (per esempio 7 giorni) per approvare o contestare.
6. Alla fine della finestra parte il payout, meno la commissione di piattaforma.

Nel piano propongo la finestra di revisione al posto del payout immediato alla consegna. Senza di essa il cliente non ha tutele, e questo porta chargeback e contestazioni.

**Punti italiani**
- La fattura valida è un XML FatturaPA via SdI. Per l'MVP consiglio di non integrare SdI: l'app gestisce il pagamento e una ricevuta o richiesta di pagamento, e il freelancer emette la fattura elettronica col suo strumento. Il documento non va chiamato "fattura" nell'interfaccia.
- Il modello dati prevede già regime forfettario/ordinario, natura IVA, bollo da 2 euro, ritenuta d'acconto e cassa previdenziale.
- Serve il parere di un commercialista su quando il denaro in custodia conta come incassato.

**Stack**
- Next.js 15 con TypeScript su Vercel, Firebase Auth e Firestore.
- Gli stati dei pagamenti cambiano solo da webhook e codice server, con importi in centesimi e un log degli eventi.
- Cron di Vercel per la scadenza della revisione e per il payout. Email con un provider gratuito.
- Fuori dall'MVP: SdI, abbonamenti, milestone, chat, app mobile.
- Stima: circa 6-7 settimane, non validata.

**Quattro verifiche prima di costruire**
1. Conferma scritta del provider sulla custodia fino alla consegna.
2. Parere legale breve sul perimetro dei servizi di pagamento e sui termini di servizio.
3. Parere del commercialista.
4. Scelta tra opzione A (il freelancer emette la fattura altrove) e opzione B (integrare un intermediario SdI).

**Mi servono le tue risposte su**
1. Chi è l'entità legale che gestisce la piattaforma? Hai già una P.IVA o una società?
2. Va bene Stripe Connect, con commissioni variabili e senza free tier?
3. Il payout parte subito alla consegna o dopo la finestra di revisione?
4. I clienti sono aziende, consumatori o entrambi?
5. Fattura: opzione A o B?
6. Modello di commissione: percentuale, fisso o abbonamento? Chi paga le commissioni della carta?
7. Volumi attesi e importo massimo per transazione.
8. Firestore o un database relazionale per il registro dei pagamenti?
9. Chi decide nelle contestazioni, almeno all'inizio?
10. Hai qualche freelancer per una beta chiusa?

Non ho scritto codice e non ho creato account. Mi fermo qui finché non rispondi, soprattutto sul punto 3 e sulla scelta del provider.
