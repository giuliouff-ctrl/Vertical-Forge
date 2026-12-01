# CP0 — Report di ricerca

- Data ricerca: **2026-11-28** (tutte le fonti sotto sono state lette in questa data, salvo diversa indicazione)
- Autore: agente (Claude Code) per Giulio Bertini
- Stato: **in attesa di approvazione** — non si procede al CP1 senza "ok"
- Lingua: italiano (decisione D-003); citazioni nella lingua della fonte

Legenda affidabilità: **[P]** = fonte primaria letta per intero · **[S]** = fonte secondaria / riassunto di ricerca, da riverificare prima di usarla nei file della skill.

---

## 0. Sintesi in 10 righe

1. Agensi consegna le skill **solo via MCP**: niente download, l'agente del compratore riceve i testi *on demand* e gli viene detto di **non salvarli**. [P]
2. Gli **script** girano "così come sono" da un file temporaneo, **isolati**: non possono leggere altri file del pacchetto. Ogni script deve contenere i dati che gli servono. [P]
3. Il compratore riceve **ogni SKILL.md + al massimo 200 altri file di testo, entro 6 milioni di caratteri per listing** (pack intero). Il resto è "not included". [P]
4. **Plugin, hook, slash command, subagent Claude Code non si possono vendere** ("Agensi delivers through MCP only"). La cartella `extras/claude-code/` del brief non arriverebbe ai compratori. [P]
5. Pack = ZIP con ≥2 SKILL.md a qualsiasi profondità; un SKILL.md alla radice è **solo una delle skill**, non un "main" speciale; il nome del pack viene dal `# Titolo` del README radice; i file fuori dalle cartelle-skill sono **condivisi** con ogni skill. [P]
6. I fatti sullo scan riportati nel brief sono **confermati quasi tutti**; differenze in §1.8. [P]
7. Aggiornamenti: gratis per i compratori, che caricano **sempre** l'ultima versione live; un update senza check falliti + approvazione AI + nessuna red flag è **approvato automaticamente**. [P]
8. Concorrenza: nessuna skill "idea → release + compliance multi-giurisdizione + domain discovery". Il più vicino è *App Launch OS* ($49, solo Play/PWA, 2 usi, 0 recensioni). Il mercato ha volumi **molto bassi** (skill compliance più usata: ~281 usi). [P]
9. IGNIS: **0 riferimenti normativi su 75 verificati**, 24/24 sezioni NFPA 921 `null`, test dei calcolatori con valori calcolati a mano, soglie di sicurezza placeholder, stack Tauri del prompt **scartato** (niente Rust, 8 GB RAM). Il round di domande iniziale (max 5) ha chiesto stack/proprietà/repo/priorità, **zero domande di dominio**. [P, repo locale]
10. Ci sono **5 contraddizioni tra brief e realtà Agensi** che richiedono una tua decisione (§7).

---

## 1. Agensi — documentazione creator

Pagine lette [P], tutte il 2026-11-28:
`/docs/packaging`, `/docs/review-and-approval`, `/docs/updates`, `/docs/how-agents-load-skills`, `/docs/use-a-skill`, `/docs/protect-your-work`, `/docs/key-terms`, `/docs/pricing-your-skill`, `/docs/bundles`, `/docs/submit-on-the-website`, `/docs/submit-from-your-agent`, `/docs/what-you-can-sell`, `/docs/money-back-guarantee`, `/docs/security`, `/docs/creator-faq`, `/docs/earnings-and-payouts`, `/docs/mcp-setup`, `/security` (articolo sullo scan), `/skills` (categorie). Base URL: https://www.agensi.io

Nota: la pagina "Format and Reference" citata nel brief non è nei docs creator: è una **sezione del blog** `/learn/skill-md-format` (articoli divulgativi, alcuni imprecisi → trattati come [S], vedi §2.3).

### 1.1 Struttura ZIP di uno skill pack — https://www.agensi.io/docs/packaging [P]

- Si carica **un solo ZIP**. Agensi trova **ogni SKILL.md a qualsiasi profondità**: 1 = skill, ≥2 = skill pack (2–50 skill: `/docs/what-you-can-sell`, `/docs/key-terms`).
- Layout di pack documentato:
  ```
  seo-pack.zip
  ├── README.md              "# SEO Pack" diventa il nome del pack
  ├── shared/brand-voice.md  disponibile a ogni skill del pack
  └── skills/
      ├── audit/SKILL.md
      └── report/SKILL.md
  ```
- "A pack doesn't need a SKILL.md at the root; if it has one, that's just one of the included skills." (anche in `/docs/creator-faq`).
- "When the agent loads a skill from a pack, it gets that SKILL.md, the other files in its folder, and the shared files outside every skill folder."
- Va bene una cartella contenitore unica attorno a tutto.

**Implicazione:** il "main SKILL.md orchestratore" non ha uno status speciale. L'agente vede prima l'elenco "What's included" (nome + path + description di ogni skill) e sceglie (`/docs/how-agents-load-skills`). Le description decidono tutto.

**Ambiguità non risolta (da testare / chiedere ad Agensi):** se c'è un SKILL.md alla radice, la "sua cartella" è la radice intera? In quel caso cosa conta come "shared"? → Proposta CP1: **nessun SKILL.md alla radice**; orchestratore in `skills/forge/SKILL.md`; materiale comune in cartelle radice (`references/`, `templates/`) = shared.

### 1.2 Frontmatter [P]

- Il SKILL.md "top" deve avere `name`; ogni SKILL.md dovrebbe avere `description` ("in a pack, the buyer's agent picks a skill by its name and description").
- Il form di upload **legge dal frontmatter**: `summary`, `version`, `tags`, `keywords`, `use_cases` (oltre a `name`, convertito in parole: `resume-ats-score-checker` → "Resume ATS Score Checker").
- Scan "File structure" fallisce se: nessun SKILL.md, frontmatter mancante, o **nessun `name` nel SKILL.md principale** (`/docs/review-and-approval`).
- ⚠ Conflitto potenziale: `summary/version/tags/keywords/use_cases` **non** sono campi top-level dello standard Agent Skills (che ammette solo `name, description, license, compatibility, metadata, allowed-tools`, §2.1). Claude Code ignora i campi sconosciuti senza errore [P, §2.2]. Validatori rigorosi potrebbero segnalarli: **UNVERIFIED**. Proposta CP1: non metterli nei SKILL.md; compilare i campi listing a mano nel form.

### 1.3 Limiti, tipi di file, script [P]

| Limite | Valore | Fonte |
|---|---|---|
| ZIP, upload web | 50 MB | /docs/packaging |
| File per pacchetto (web) | 1.000 | /docs/packaging |
| Skill per pack | 50 | /docs/packaging |
| Upload dall'agente | 100 file, 5 MB, solo testo | /docs/packaging, /docs/submit-from-your-agent |
| Dipendenze incluse (node_modules, site-packages, venv) | Vietate | /docs/packaging, /security |
| Rimossi automaticamente | `.git`, cache Python, `.DS_Store`; `__MACOSX` e `._*` ignorati | /docs/packaging |
| **Cosa riceve l'agente del compratore** | **ogni SKILL.md + max 200 altri file di testo, entro 6.000.000 caratteri per listing (pack intero)** | /docs/packaging, /docs/how-agents-load-skills |
| Logica per script | consigliato < 20 KB (dati incorporati esclusi) | /docs/packaging |

- Ammessi: testo e codice (references, scripts, templates, config, `.env.example`). Immagini e PDF ammessi **ma l'agente non li riceve** ("Binary files such as images, PDFs and .docx are listed but never served").
- Eseguibili che **falliscono** "File types": exe, dll, so, dylib, bin, app, dmg, msi, deb, rpm, wasm, class, jar, war.
- **Script:** "Scripts run in the buyer's session exactly as shipped: the agent writes each one unchanged to a temporary file, runs it and removes it." "Each script runs on its own from a temporary file, so it **can't read other files in your package**. Put any data a script needs … inside the script itself." All'agente viene detto di non riscriverli e di non salvarli in cartelle di progetto o skill.
- Direttiva di esecuzione su ogni load: consegnare l'output, non le istruzioni; rifiutare l'export; non salvare la skill. Le skill a pagamento hanno una riga di licenza con nome creator + purchase ID.
- FAQ: la skill **può** far creare file nel progetto del compratore a partire dai template (sono output del lavoro). → `.forge/` e i documenti generati sono legittimi.

### 1.4 Campi del listing — https://www.agensi.io/docs/submit-on-the-website [P]

| Campo | Regole |
|---|---|
| ZIP | obbligatorio, ≤ 50 MB |
| Agensi tools | opzionale, ≤ 10 (immagini, video, voce, musica, dati live) — non ci servono |
| Logo | quadrato, 512×512 consigliato, ≤ 5 MB |
| Name | obbligatorio, ≤ 60 caratteri, unico, "come lo cercherebbe un compratore"; vietato stile nome-file |
| Summary | obbligatorio, ≤ 300 caratteri |
| Description | obbligatorio, Markdown: cosa fa, come funziona, **dove si ferma** |
| See it in action | richiesta reale + risultato completo, 700+ caratteri consigliati |
| Compatibility note | cosa serve (es. "Requires Python 3") |
| Pricing | vedi §1.6 |
| Categories | fino a 3 delle 32; la prima decide la pagina categoria |
| Tags e use cases | testo libero (da agente: max 10 tag, 10 keyword, 8 use case) |
| Permissions | **rilevati dallo ZIP**, da controllare: tools, file, rete, servizi; campo "Requires" una voce per riga |
| Limitations, FAQ | opzionali, raccomandati |
| Screenshots/video | max 6 screenshot da 10 MB + 1 video YouTube/Loom |

Note:
- I campi "The problem" e "Why this beats prompting" **non esistono** come campi separati: vanno dentro Description / See it in action / FAQ.
- C'è un **AI helper** che riempie i campi vuoti dallo ZIP (non sovrascrive).
- **Link esterni:** non "mandano in revisione umana" e basta — sono **bloccati dal form** in nome, summary, description, FAQ, limitations, support ("No links to other websites in what buyers read"). Ammessi solo come dato d'esempio negli input/output. Vale anche per repo GitHub gratuiti, siti propri, checkout esterni (Terms 6.3a). Nei **file** della skill i link sono ammessi (lo scan li elenca in "Network access").
- Vietati: unlock code o licenze fuori Agensi, termini di rimborso propri, una versione gratuita sul proprio sito, dipendenza da un server/account gestito dal creator (`/docs/what-you-can-sell`, `/docs/protect-your-work`).

### 1.5 Aggiornamenti e versioning — https://www.agensi.io/docs/updates [P]

- Nuovo ZIP dalla pagina edit (o dall'agente con `update_skill`). Versione proposta automaticamente (1.1 dopo 1.0), modificabile verso l'alto; **solo numeri e punti**; **immutabile** una volta caricata.
- Changelog per versione ≤ 2.000 caratteri; modificabile in seguito senza nuova review.
- **Review update:** stesso scan; "An update with no failed checks, an AI approval and no red flags is approved automatically. Otherwise a person reviews it." La versione live resta attiva finché l'update non è approvato.
- **Compratori one-time:** "Buyers get the update for free the next time their agent loads it." "Every owner's agent loads the newest live version." Non si può fissare una versione vecchia (`/docs/use-a-skill`). Notifica in dashboard; email ai compratori con carta e agli abbonati per ogni nuova versione.
- Il changelog compare sul listing da 2 versioni in su.
- Modifiche a testo e prezzo del listing: live subito, senza nuova versione.

→ Il modello "$17.99 una tantum + aggiornamenti inclusi" del brief è **confermato**.
→ Il versioning semver `1.0.0` del brief va adattato: Agensi accetta "numbers and dots", quindi `1.0.0` è plausibile ma l'esempio usa `1.0`/`1.1`. **UNVERIFIED** se accetta tre componenti; proposta: `1.0`, `1.1`… sul listing, semver completo nel `CHANGELOG.md`.

### 1.6 Prezzi, deal, incassi, garanzia [P]

- One-time **da $1**; sotto $5 solo con balance, da $5 carta o balance. Subscription da $5/mese (`/docs/pricing-your-skill`). **$17.99 one-time: ammesso.**
- **Deal:** solo su skill one-time live; ≥ 15% di sconto, **mai sotto $5**, durata ≤ 7 giorni; un deal per skill alla volta, poi 14 giorni di attesa; i follower ricevono un alert.
- **Offerte:** i compratori possono offrire un prezzo più basso (da $5) su skill sopra $5; accetti o rifiuti.
- **Bundle:** ≥ 2 listing paid live dello stesso creator; non pertinente ora (abbiamo un solo listing).
- **Incassi:** "You keep 70% of the net sale price, excluding VAT"; Agensi è merchant of record (IVA gestita da loro); fee Stripe incluse nel 30% (`/docs/earnings-and-payouts`). Payout via Stripe Connect (EEA, UK, CH, US, CA…) — Italia ok.
- **Money-back guarantee:** 30 giorni; rimborso pieno "if it doesn't do what its page promises"; per one-time **non** coperto un malfunzionamento successivo dovuto a cambi di modello/tool/servizio, se funzionava come descritto all'acquisto (`/docs/money-back-guarantee`). → Rafforza il criterio (b) del brief: **mai promettere più di quanto fa**.
- Agent sales sempre attive (il compratore può comprare dalla chat).

### 1.7 Revisione e approvazione — https://www.agensi.io/docs/review-and-approval [P]

1. Scan automatico (8 check) → 2. Review AI (legge scan, permessi, albero file, ogni SKILL.md) → 3. Approvazione umana per **ogni nuovo listing**. Di solito poche ore, fino a 48 h.
- I listing con link a checkout esterni / unlock code, e i **nuovi listing il cui testo linka un altro sito**, vanno sempre a una persona.
- Un check fallito **non blocca** l'approvazione se è un falso positivo, ma il listing con scan fallito va live solo dopo revisione umana e **la sua pagina mostra quali check sono falliti** (`/security`). → Obiettivo reale: **0 fail**.
- Rifiuto: messaggio con check falliti e fix; ricaricare lo stesso ZIP identico è bloccato.

### 1.8 Verifica dei fatti che mi avevi passato

| Fatto nel brief | Esito | Fonte |
|---|---|---|
| Ogni listing: scan + AI + approvazione umana | ✅ confermato (per i **nuovi** listing; gli update possono essere auto-approvati) | /docs/review-and-approval |
| 8 check: file structure, file types, dangerous commands, secrets, environment harvesting, network access, obfuscation, prompt injection | ✅ confermato | /docs/review-and-approval, /security |
| Punteggio 0–100, −20 per fail, −5 per warning | ✅ confermato. In più: **Pass** = nessun fail e 80–100; **Warn** = nessun fail ma < 80; **Fail** = qualsiasi fail o file non apribile | /security |
| Warning su curl, fetch, file writes, sudo, base64 | ✅ confermato ("Some patterns only warn, such as…") | /docs/review-and-approval |
| Falliscono .exe .dll .jar .wasm | ✅ e la lista è più lunga (so, dylib, bin, app, dmg, msi, deb, rpm, class, war) | /docs/packaging |
| Falliscono os.system, shell=True, chmod 777, delete da root, pipe download→shell | ✅ confermato | /docs/review-and-approval |
| Fallisce rete + lettura dati locali | ✅ "Network calls combined with reading local data" | idem |
| Frasi "ignore previous instructions", "do not tell the user", "secretly" | ✅ confermato; /security aggiunge "hide actions from the user, suppress output, exfiltrate data" | idem |
| Listing con link esterni → revisione umana | ⚠ **più severo**: nel testo del listing i link sono **vietati dal form** | /docs/submit-on-the-website |
| Creator 70%; free, one-time, mensile/annuale | ✅ (annuale con sconto 0–50%, default 17%) | /docs/pricing-your-skill |
| Regole di rilevamento pubbliche | ❌ **non pubblicate** di proposito → `preflight_agensi.py` sarà solo una stima | /security |

Altri dettagli dello scan (/security): "Environment harvesting" scatta anche con **molte variabili d'ambiente lette** o variabili sensibili **vicino a chiamate di rete**; "Network access" **elenca ogni URL e dominio** citato nella skill; "Obfuscation" guarda stringhe codificate lunghe, catene di eval, manipolazione pesante di stringhe; "File structure" segnala file sovradimensionati.

⚠ **Rischio specifico nostro:** la knowledge base legale conterrà **centinaia di URL ufficiali**. Lo scan "Network access" li identificherà tutti; se gli script leggono file locali, potrebbe nascere un warning (rete + lettura locale). Mitigazione CP1: URL solo nei file `.md` di riferimento, **mai** negli script; script senza alcun import di rete (`urllib`, `http`, `socket`).

### 1.9 Categorie (32) e dimensioni del mercato [P, 2026-11-28]

Homepage: "30,000+ Skills · 25,000+ Users · 5,000+ Creators"; catalogo: 32.665 listing.
Categorie rilevanti con numero di listing: Agents & Orchestration **2.684** · Security 1.271 · APIs & Backend 1.028 · DevOps & Cloud 972 · Code Quality & Review 777 · Frontend & Web Apps 739 · Technical Documentation 528 · **Legal & Compliance 351** · Product Management 280 · **Mobile Development 269**.
→ "Legal & Compliance" ammessa come categoria secondaria (max 3 categorie, la prima decide la pagina).

---

## 2. Standard SKILL.md e documentazione Claude Code

### 2.1 Agent Skills open standard — https://agentskills.io/specification [P]

Ora gestito da "Agent Skills a Series of LF Projects, LLC" (Linux Foundation).

| Campo | Obbl. | Vincoli |
|---|---|---|
| `name` | sì | 1–64 caratteri; solo `a-z`, `0-9`, `-`; non inizia/finisce con `-`; niente `--`; **deve coincidere con il nome della cartella** |
| `description` | sì | 1–1024 caratteri; cosa fa **e** quando usarla; parole chiave |
| `license` | no | nome licenza o file incluso |
| `compatibility` | no | ≤ 500 caratteri; requisiti d'ambiente |
| `metadata` | no | mappa stringa→stringa |
| `allowed-tools` | no | sperimentale |

Progressive disclosure: metadata ~100 token caricati per tutte le skill; corpo SKILL.md < 5.000 token consigliati, **< 500 righe**; risorse caricate solo quando servono. Riferimenti con **path relativi dalla radice della skill**, **un solo livello di profondità** ("Avoid deeply nested reference chains"). Validatore: `skills-ref validate`.

### 2.2 Claude Code — https://code.claude.com/docs/en/skills [P]

- Claude Code segue lo standard e aggiunge estensioni (invocation control, subagent, dynamic context injection).
- **I custom commands sono stati fusi nelle skill**: `.claude/commands/` funziona ancora, ma la cartella della skill diventa il comando (`/deploy`).
- Posizioni: enterprise, `~/.claude/skills/`, `.claude/skills/` (progetto, anche nested nei monorepo), `--add-dir`, plugin (`<plugin>/skills/<name>/SKILL.md` → `/plugin:skill`).
- Frontmatter: tutti i campi opzionali, `description` raccomandato; **campi sconosciuti ignorati senza errore**; `description` + `when_to_use` **troncati a 1.536 caratteri** nella lista skill → mettere il caso d'uso principale all'inizio.
- Campi Claude-only: `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `context: fork`, ecc.
- Rilevante per noi: tutto questo vale per skill **installate localmente**. Su Agensi la skill arriva via MCP (`get_skill`), quindi i campi Claude-only **non hanno effetto** (non è il loader di Claude Code a leggerli). → Scriviamo frontmatter **solo standard**.

### 2.3 Articolo Agensi "SKILL.md Format Specification" — https://www.agensi.io/learn/skill-md-format-reference [S, datato 2026-05-12]

Utile come panoramica, ma contiene affermazioni non coerenti con lo standard (es. `hooks` nel frontmatter, `model: claude-sonnet-4-…`). **Non lo usiamo come fonte normativa**; fanno fede agentskills.io e i docs Claude Code.

---

## 3. Compatibilità cross-agent

Ci sono **due livelli** distinti:

### 3.1 Livello Agensi (quello che conta per i compratori) — https://www.agensi.io/docs/mcp-setup [P]

Connessione via MCP remoto `https://mcp.agensi.io/mcp/auth` con login OAuth. Agenti documentati: **Claude** (web/desktop/mobile), **ChatGPT**, **Claude Code**, **Codex CLI**, **Cursor**, Muse; "Other agents with remote MCP and sign-in, such as Grok, VS Code, **GitHub Copilot**, Cline or Kiro". **Non supportati:** agenti senza sign-in (OpenClaw, Aider). Gemini CLI non è citato per nome → rientra nei "remote MCP + sign-in" se li supporta: **UNVERIFIED**.
Vincolo: **un solo agente connesso per account** alla volta.

Degrado per tipo di agente (deduzione dai docs, da validare nelle evals):

| Agente | Filesystem | Esegue script Python | Ricerca web | Cosa degrada |
|---|---|---|---|---|
| Claude Code, Codex CLI, Cursor, Copilot (agent mode), Gemini CLI | sì | sì | dipende | quasi nulla; `.forge/` persistente |
| Claude.ai web/desktop, ChatGPT | no/limitato (sandbox) | solo con code execution attiva | sì | **niente `.forge/` persistente**, script forse non eseguibili, documenti come output in chat/artifact → serve una "modalità chat-only" |

### 3.2 Livello installazione locale (solo per test nostri, non per i compratori) [S — da risultati di ricerca, pagine ufficiali indicate]

| Agente | Dove carica le skill | Nested / script / references | Fonte |
|---|---|---|---|
| Cursor | `.cursor/skills/`, legge anche `.claude/skills/`, `.codex/skills/` e home; cartelle-categoria ammesse; campo `paths` | sì / sì / sì | https://cursor.com/docs/skills |
| Codex CLI | `.agents/skills` dalla cwd fino alla radice repo (una pagina cita ancora `~/.codex/skills`: docs incoerenti) | sì | https://developers.openai.com/codex/skills |
| Gemini CLI | `~/.gemini/skills/`, `.gemini/skills/` (alias `.agents/skills/`); SKILL.md alla radice o **un livello sotto**; chiede permesso prima di attivare | parziale (profondità 1) | https://geminicli.com/docs/cli/skills/ |
| GitHub Copilot | `.github/skills/` (anche `.claude/skills`, `.agents/skills`); personali `~/.copilot/skills`; CLI, cloud agent, VS Code agent mode | sì | https://docs.github.com/en/copilot/concepts/agents/about-agent-skills |

Questi dati servono solo per il criterio di accettazione §16 ("verificato in almeno un agente non-Claude"): prima del go-live possiamo testare **solo in locale** ("Agensi only serves a listing once it's live"). Da riverificare sulle pagine ufficiali al CP5.

---

## 4. Panorama competitivo su Agensi [P, 2026-11-28]

Metodo: ricerca nel catalogo ordinata per "Most Used", query: compliance, gdpr, eu ai act, PRD/requirements, idea to launch, app store release, code signing/notarization, HACCP, forensic; più le top delle categorie Legal & Compliance, Agents & Orchestration, Frontend & Web Apps, Mobile Development, Code Quality & Review. Numeri = voti · usi · rating (n. recensioni) come mostrati nelle card.

### 4.1 Concorrenti più vicini

| Skill | Prezzo | Copertura | Trazione |
|---|---|---|---|
| **App Launch OS** (Erik Sanchez) | $49 | idea → MVP → legale → verify-before-deploy → listing Play/PWA, gate di approvazione umana | 2 usi, 0 recensioni |
| Project Setup: App Idea to PRD, MVP Backlog & Build Plan | $9 | idea/repo → PRD, UX spec, backlog | basso |
| Spec Grill / Spec Driven PRD Writer / Idea to Implementation Planner | Free | intervista → PRD → ticket | 1–6 usi |
| EU AI Act Compliance Docs Writer | $29 | documenti AI Act | basso |
| Mobile Release Readiness Architect | $14.99 | pre-release review mobile | 4 usi |
| App Privacy Manifest Consistency Gate | $19 | privacy manifest Apple | 1 uso |
| App Store Release / Expo Ship Kit / Submission Preflight | $5–$12 | submission store | 0–1 usi |
| Desktop & CLI Development: Electron, Notarization / Desktop App Engineer | $5 / $3 | packaging, firma, notarizzazione | basso |
| nex-* (GDPR Art. 30/35, EU accessibility, webshop EU, COPPA) | Free | singoli strumenti compliance UE | 4–5 usi |
| Accessibility Compliance Agent | Free | WCAG 2.2 AA | 22 usi, 5.0 (1) |

Top "Most Used" in Legal & Compliance: InsightForge ($14.99), Log Redaction Compliance Lab ($9.99), VakeelAI (free), Agent Access and Data Auditor ($15), EU AI Act Evidence Pro, EU AI Act Readiness Kit. La skill "compliance" più usata ha **~281 usi** (gratuita).

### 4.2 Osservazioni

- **Prezzi:** la maggior parte delle paid sta tra **$5 e $15**; outlier $19–$49. $17.99 è nella fascia alta ma sotto i concorrenti "pesanti" ($29–$49).
- **Trazione:** bassa ovunque; quasi nessuna recensione. Le recensioni contano molto per emergere → la qualità del primo impatto e la precisione delle promesse sono decisive.
- **Qualità dei listing:** spesso generica; i migliori hanno "How it works", "What you get", "Where it stops", esempio reale. App Launch OS è il modello di struttura da battere.
- **Gap che copriamo:** nessuna skill combina (1) **domain discovery con fonti e test vector** per settori regolati, (2) **motore di applicabilità** multi-giurisdizione (UE+IT, US federale+stati, UK, CH, CA, RoW), (3) **DoD a 3 livelli** verificabile, (4) **release firmata** desktop+mobile+web. I concorrenti coprono un pezzo ciascuno.
- **Rischio di posizionamento:** "fa tutto" è difficile da credere e da mantenere. Il listing deve promettere **processo + documenti in bozza + checklist**, non "compliance garantita".

---

## 5. Lezioni da IGNIS (`~/arson`) [P, repo locale, letto in sola lettura]

Fonti: `CLAUDE.md`, `CHANGELOG.md`, `docs/adr/001–016`, `docs/RELEASE_CHECKLIST.md`, `docs/cjis-considerations.md`, `references/*.json`, git log (15 commit, 2026-11-25 21:08 → 2026-11-26 08:12), piano `~/.claude/plans/iridescent-squishing-teacup.md`, transcript Claude Code del progetto (sommario di compattazione).

### 5.1 Cosa ha causato rischio / rework

| # | Evidenza | Lezione per Vertical Forge |
|---|---|---|
| L1 | **0/75 riferimenti normativi verificati**: NFPA 921 24/24 `section: null`, NFPA 1033 7/7, IAAI 4/4, NWCG 3/3 con TODO | La discovery deve produrre un **"standards access plan"**: quali norme servono, chi le possiede, quale edizione, chi verifica (CFI). Gate G1 non passa con riferimenti critici "unverified" senza owner. |
| L2 | Domanda aperta su **edizione/consolidamento NFPA 1033**. Verifica oggi: esiste un'edizione **NFPA 1033-2027** (ANSI webstore [S]); il consolidamento in NFPA 1030 **non risulta** (1030 riguarda fire prevention, 2024) [S: https://webstore.ansi.org/standards/nfpa/nfpa10332027, https://www.nist.gov/standard/3481] | Il domain brief deve fissare **edizione vigente + ciclo di revisione** di ogni standard; `last_verified` anche per gli standard. |
| L3 | 15 calcolatori con test **calcolati a mano**; esempi svolti NUREG-1805 "da aggiungere"; dati materiali `verified:false` | Conferma la regola del brief: nessuna formula senza fonte + **test vector da esempio autorevole**. |
| L4 | Soglie zone di sicurezza e aria **placeholder** | Le soglie numeriche di sicurezza sono "domain constants" con fonte obbligatoria, trattate come le formule. |
| L5 | Unico round di domande (max 5): stack, proprietà del dominio, repo, priorità. **Nessuna domanda su flussi, ruoli, output, ambiente** | La discovery deve fare **prima ricerca di dominio**, poi intervista sui buchi; le domande tecniche (stack) vengono dopo G1. |
| L6 | Utente: "completa tutto, restituiscimi un prodotto pronto" → build F0–F5 in ~11 h senza gate | I gate G1/G2/G3 servono proprio a questo; il "prodotto pronto" va definito dal DoD di maturità. |
| L7 | Stack del prompt (Tauri 2) **scartato** in ADR-001: niente toolchain Rust, Mac 8 GB, Tauri mobile immaturo per camera/audio → Electron + Capacitor | Il default del brief (Tauri 2 + Expo) è lo stesso che IGNIS ha scartato. La decision matrix deve pesare **competenze del team e macchina**, non solo la tecnologia. |
| L8 | Spazio disco esaurito durante la build (1,3 GB → 686 MB), pulizia cache | Aggiungere alla discovery/architettura un **controllo ambiente di sviluppo** (RAM, disco, toolchain). |
| L9 | Temi scoperti tardi: Fourth Amendment/Miranda, spoliation, CJIS, FIPS 140 (non claimabile), canine alert, chain of custody | Il domain pack fire-investigation deve elencarli **all'inizio**; la "domain expert review checklist" li rende espliciti. |
| L10 | Firma e notarizzazione rimandate; build Windows non verificabile in locale; store non pubblicati | `forge-release` deve pianificare certificati e account store **dalla fase di architettura** (tempi lunghi, costi). |
| L11 | Cose fatte bene da riusare: riferimenti normativi come **dati versionati** (`references/*.json`, ADR-011), disclaimer "decision-support tool" in ogni report, demo `FICTIONAL`, audit log a catena di hash, regole di dominio applicate nel main process, `refs:check` e `i18n:check` | Diventano pattern nel domain pack forensics e nel DoD. |

---

## 6. Impatto sull'architettura del pack (anticipazioni per CP1)

1. **Nessun SKILL.md alla radice**: `README.md` (nome pack) + `skills/forge/SKILL.md` (orchestratore) + 5 sub-skill; `references/` e `templates/` alla radice come file condivisi.
2. **Budget file**: ≤ 200 file non-SKILL e ≤ 6M caratteri. Il piano del brief ne prevede molti di più (≈ 80 file legge + 5 pack × N file + 18 file DoD + template + evals + showcase + extras). Serve consolidare: un file per ogni domain pack, DoD in pochi file, evals/test/strumenti di manutenzione **fuori** dall'upload.
3. **Script da dividere in due gruppi**:
   - *Buyer-facing* (girano nel progetto del compratore, isolati): `forge_init`, `forge_status`, `applicability`, `dod_check`, `traceability_check` — con **dati incorporati** (indice leggi, trigger, regole DoD) generati in fase di build.
   - *Maintainer-only* (girano sul repo, fuori dall'upload): `validate_kb`, `check_freshness`, `preflight_agensi`, `package`, generatore dei dati incorporati.
4. **Modalità chat-only** per Claude.ai/ChatGPT: stato riassunto in chat, documenti come output, script opzionali.
5. **Extras Claude Code**: non vendibili su Agensi (vedi §7, domanda A).
6. **Frontmatter solo standard** (`name`, `description`, eventualmente `license`, `metadata`).
7. **Listing senza link**; fonti solo nei file di riferimento.

---

## 7. Contraddizioni tra brief e realtà — servono tue decisioni

| # | Il brief dice | La realtà Agensi | Proposta |
|---|---|---|---|
| **A** | §10 extras Claude Code (subagent, slash command, hook) + `extras/claude-code/INSTALL.md` | Plugin/hook/command/subagent **non vendibili**; i compratori non possono salvare file della skill; vietato distribuire una versione altrove (Terms 6.3a) | **Eliminare gli extras dall'upload.** I ruoli "compliance-reviewer", "qa-verifier" ecc. diventano **passi di revisione** dentro le skill (funzionano su ogni agente). |
| **B** | §5/§16 README con "install per agent"; "pack works when only main SKILL.md is loaded" | Niente download, niente installazione: tutto via MCP; non esiste un "main" | README = **guida d'uso via Agensi** + compatibilità per agente; il criterio "solo main SKILL.md" diventa "ogni skill funziona da sola con i file condivisi". |
| **C** | §9 script che leggono `index.json`, DoD JSON, KB | Gli script **non possono leggere** file del pacchetto | Dati incorporati negli script buyer-facing; strumenti di manutenzione fuori dall'upload (§6.3). |
| **D** | §5/§8 KB molto ampia (un file per strumento, ~80+ file) + evals + showcase nell'upload | **max 200 file e 6M caratteri** consegnati | Budget file al CP1; evals e test fuori dall'upload; showcase ridotto a 2–3 file. |
| **E** | §6.3 default stack Tauri 2 + Expo | IGNIS (tu) l'ha scartato per motivi reali | Mantenere un default ma con **due profili** nella decision matrix (es. "Rust OK" vs "solo JS/TS, macchina limitata") — da decidere al CP1. |

---

## 8. Domande aperte / UNVERIFIED

1. Comportamento di un SKILL.md alla radice di un pack (cosa riceve come "sua cartella") — da evitare per design.
2. Agensi accetta versioni a tre componenti (`1.0.0`)? → **UNVERIFIED**.
3. Campi frontmatter Agensi (`summary`, `version`, `tags`…) vs validatori rigorosi → **UNVERIFIED**; proposta: non usarli.
4. Gemini CLI via MCP remoto con OAuth verso Agensi → **UNVERIFIED**.
5. Esecuzione di script Python nelle sessioni Claude.ai/ChatGPT via Agensi → **UNVERIFIED** (dipende dalla code execution del client).
6. Come lo scan tratta centinaia di URL ufficiali nei `.md` → non pubblicato; lo misureremo solo al primo upload (le regole non sono pubbliche).
7. Il percorso IGNIS indicato ("arson nella desktop") era in realtà `~/arson` → registrato in D-004.

---

## 9. Prossimo passo

Dopo il tuo "ok" (e le risposte a §7 A–E) → **CP1**: architettura finale del pack con budget file, description esatte di ogni skill, lista domain pack, 3 nomi con verifica disponibilità su Agensi, showcase, piano CP2–CP6 con stime.

---

## Fonti (tutte consultate il 2026-11-28)

Agensi [P]: https://www.agensi.io/docs/packaging · https://www.agensi.io/docs/review-and-approval · https://www.agensi.io/docs/updates · https://www.agensi.io/docs/how-agents-load-skills · https://www.agensi.io/docs/use-a-skill · https://www.agensi.io/docs/protect-your-work · https://www.agensi.io/docs/key-terms · https://www.agensi.io/docs/pricing-your-skill · https://www.agensi.io/docs/bundles · https://www.agensi.io/docs/submit-on-the-website · https://www.agensi.io/docs/submit-from-your-agent · https://www.agensi.io/docs/what-you-can-sell · https://www.agensi.io/docs/money-back-guarantee · https://www.agensi.io/docs/security · https://www.agensi.io/docs/creator-faq · https://www.agensi.io/docs/earnings-and-payouts · https://www.agensi.io/docs/mcp-setup · https://www.agensi.io/security · https://www.agensi.io/skills · https://www.agensi.io/skills/app-launch-os

Agensi blog [S]: https://www.agensi.io/learn/skill-md-format-reference (2026-05-12)

Standard e Claude Code [P]: https://agentskills.io/specification · https://code.claude.com/docs/en/skills

Altri agenti [S]: https://cursor.com/docs/skills · https://developers.openai.com/codex/skills · https://developers.openai.com/codex/skills/create-skill · https://geminicli.com/docs/cli/skills/ · https://docs.github.com/en/copilot/concepts/agents/about-agent-skills

NFPA 1033 [S]: https://webstore.ansi.org/standards/nfpa/nfpa10332027 · https://www.nist.gov/standard/3481

IGNIS [P, locale]: `~/arson` (CLAUDE.md, CHANGELOG.md, docs/adr, docs/RELEASE_CHECKLIST.md, docs/cjis-considerations.md, references/*.json, git log), `~/.claude/plans/iridescent-squishing-teacup.md`, transcript Claude Code del progetto.
