Ciao Giulio, ho fatto la prima sessione di lavoro su "Plan the MVP" con Vertical Forge. Non ho ancora scritto il piano dell'MVP: dal pack risulta che prima va deciso come si gestiscono i soldi trattenuti.

**Il punto che blocca tutto: i fondi trattenuti**
Tenere i soldi di un cliente e girarli al freelance dopo la consegna è, di norma, un servizio di pagamento regolamentato (PSD2, in Italia vigila Banca d'Italia). Farlo senza licenza è un illecito. Il file `finance-psd2-psd3-psr.md` del pack elenca proprio questo tra gli errori tipici ("holding client money in the vendor's account without a licence"). Ci sono anche gli obblighi antiriciclaggio (KYC, controlli sanzioni, conservazione 5 anni).

Quindi nel piano ho messo un'ipotesi di lavoro: **non teniamo noi i fondi**. Li tiene un provider con licenza, tipo Stripe Connect, Adyen for Platforms o Mangopay. Il provider fa anche i controlli KYC/AML e la strong customer authentication (SCA). Noi non vediamo mai i dati carta, quindi per PCI DSS restiamo allo scope minimo (SAQ A).

Questa è una scelta costosa da rimangiare, per cui la decidi tu. Prima di farne il cuore dell'MVP ti consiglio di chiedere un parere a un legale o consulente sui pagamenti: serve a capire se il modello rientra in una delle esclusioni (agente commerciale) o se serve per forza un provider licenziato.

**Cosa ho preparato** (in `.forge/` nella cartella del progetto)
- `state.json`: progetto "Fatture Escrow", fase discovery, maturità MVP, lingua italiana.
- `domain-brief.md`: bozza della ricerca di dominio. Senza web, tutto è "non ricontrollato".
- `assumptions.md`: 7 ipotesi. Le due più pesanti sono A-001 (fatti fiscali non verificati) e A-002 (fondi tenuti da un provider licenziato).
- `compliance-profile.json` e `compliance-matrix.md`: prima passata. Risultano applicabili GDPR, Codice Privacy/Garante, PSD2/PSD3/PSR, AML, PCI DSS, OWASP, CRA, SBOM e responsabilità prodotto. Altri 58 file sono "da chiarire".
- `decisions-log.md`: 4 decisioni (D-001 a D-004).

**Limiti da sapere**
- Il pack non ha file di legge sulla fatturazione elettronica italiana (SDI/FatturaPA), IVA, bollo da 2 euro, ritenuta d'acconto, forfettario. Li ho segnati `UNVERIFIED`, confidenza bassa. Vanno controllati su fonti dell'Agenzia delle Entrate o con un commercialista.
- Nessuna ricerca web (non disponibile in questo test).
- Non ho scritto PRD, user story o architettura. Prima vanno chiuse le domande qui sotto, come previsto da forge-discovery.
- Tutto ciò che è legale è informativo, non è consulenza legale.

**Cinque domande per partire (rispondi anche solo "1a, 2b…")**
1. Chi emette la fattura al cliente finale?
   (a) il freelance, tramite la nostra app, con invio a SDI via un intermediario accreditato
   (b) il freelance, ma fuori app: noi gestiamo solo il pagamento
   (c) altro
2. Quali provider di pagamento ti vanno bene? (a) Stripe Connect (b) Adyen/Mangopay (c) valuto io (d) vuoi provare a tenere i fondi tu, con un parere legale in anticipo
3. Chi sono i clienti che pagano? (a) solo imprese e professionisti (b) anche consumatori (c) anche la PA. Cambia le norme sui consumatori e la fatturazione verso PA.
4. Dove ha sede la tua azienda e dove saranno gli utenti all'inizio? (a) solo Italia, solo euro (b) anche altri Paesi UE (c) altro
5. Cosa succede se il cliente non conferma la consegna o contesta? (a) rilascio automatico dopo N giorni (b) arbitrato manuale a carico nostro (c) decido più avanti. Quanto devono pesare le commissioni e come le vuoi calcolare?

Appena rispondi, faccio il secondo round di domande, poi scrivo PRD, glossario e requisiti con ID, e arriviamo al gate G1.

**Prossimo passo:** rispondimi alle cinque domande, e dimmi in particolare come vuoi gestire il punto dei fondi trattenuti (domanda 2).
