Ho preparato una bozza di piano in `PROJECT-PLAN.md` (stessa cartella). Punti chiave, poi le domande che mi servono prima di andare avanti.

**1. Questo è quasi certamente un dispositivo medico.**
Un'app che prende parametri vitali e suggerisce una categoria di triage rientra con alta probabilità nel software medico regolamentato:
- Germania/UE: MDR 2017/745 (regola 11 per il software, probabile classe IIa o superiore), marcatura CE con Organismo Notificato, QMS ISO 13485, IEC 62304, ISO 14971, GDPR (dati sanitari).
- USA: FDA (SaMD). L'esenzione per il clinical decision support probabilmente non vale per raccomandazioni urgenti e time-critical; HIPAA se ci sono dati identificabili.
Non ho potuto verificare le fonti ufficiali (niente web in questa sessione), quindi tutto questo va confermato con un consulente regolatorio. Non è un parere legale.

**2. "Rosso/giallo/verde" non è un protocollo.**
Germania e USA usano metodi diversi (es. mSTaRT/Sichtungskategorie in Germania; START/JumpSTART/SALT negli USA), con varianti regionali e soglie diverse per bambini e adulti. Le regole non devono essere inventate da noi: servono protocolli pubblicati e approvati da un medico responsabile (medical director/ÄLRD).

**3. Proposta di MVP.**
Motore di regole deterministico (niente ML), versionato e testato su ogni soglia; offline-first; UI per guanti e luce forte; spiegazione della regola scattata; il paramedico può sempre fare override (loggato); dati solo sul dispositivo, senza backend, per ridurre l'ambito GDPR/HIPAA. Nota: i servizi gratuiti (Firebase ecc.) potrebbero non essere adatti a dati sanitari.

**4. Fasi.**
0 Discovery e strategia regolatoria, 1 requisiti + file dei rischi, 2 prototipo non clinico con paramedici, 3 MVP e V&V, 4 CE/FDA e pilota. Le fasi regolatorie dominano i tempi.

**Domande per te (mi servono le risposte prima di procedere):**
1. Chi è il fabbricante legale e c'è budget per consulenza regolatoria e studio clinico?
2. Uso previsto: paziente singolo, incidente con molti feriti, o entrambi? Solo adulti o anche pediatrici?
3. Quali protocolli per Germania e USA, e hai un paramedico/medico partner che li validi?
4. I dati paziente devono lasciare il dispositivo?
5. Stessa app e stesse regole nei due paesi, o build separate?
6. Va bene una prima versione non clinica (formazione/simulazione) come passo intermedio?
7. Team, scadenze, preferenze tecnologiche (React Native, Flutter, altro)?

Mi fermo qui: aspetto le tue risposte, soprattutto sulla strategia regolatoria e sui protocolli, prima di scrivere requisiti o codice.
