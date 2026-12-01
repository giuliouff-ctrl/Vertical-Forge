# CP1 — Architettura finale del pack e piano CP2–CP6

- Data: **2026-11-28**
- Base: brief + decisioni D-001…D-010 (A–E approvate)
- Stato: **in attesa di approvazione** (domande in §9)

---

## 1. Principi che guidano l'architettura

1. **Consegna via MCP** (CP0 §1): l'agente vede prima l'elenco delle skill (nome + description), ne carica una, riceve il suo SKILL.md + i file della sua cartella + i file condivisi, e scarica ogni file solo quando gli serve.
2. **Nessun SKILL.md alla radice**: il nome del pack viene dal `# Titolo` di `README.md`; l'ingresso è la skill `forge-start`.
3. **Riferimenti locali vs condivisi**: ciò che serve a una sola fase sta nella cartella della skill; ciò che serve a più fasi (leggi, DoD, domain pack, template, script) sta alla radice ed è "shared".
4. **Path**: ogni SKILL.md dichiara in testa che i path sono **relativi alla radice del pack**; i riferimenti locali usano `references/<file>` dentro la cartella della skill. Un solo livello di rimando (regola dello standard).
5. **Script buyer-facing autosufficienti**: dati incorporati (regole DoD, indice leggi, trigger), **nessun URL dentro gli script** (gli URL stanno solo nei `.md`, così lo scan non vede "rete + lettura locale" nello stesso file).
6. **Frontmatter solo standard**: `name`, `description`, `license`, `metadata` (D-005).
7. **Due modalità d'uso**: *coding agent* (filesystem + script: Claude Code, Codex, Cursor, Copilot, Gemini CLI) e *chat-only* (Claude.ai, ChatGPT: stato riassunto in chat, documenti come output, script opzionali). Il listing lo dirà chiaramente.

---

## 2. Albero dell'upload (radice ZIP = `vertical-forge/`)

Conteggio tra parentesi = file non-SKILL.md che contano nel limite di 200.

```
vertical-forge/
├── README.md                         # "# <Pack name>": uso via Agensi, compatibilità, disclaimer      (1)
├── CHANGELOG.md                      # versioni datate; sezione legale separata                        (1)
├── LEGAL-UPDATES.md                  # ogni modifica a file di legge: data + fonte                     (1)
│
├── skills/
│   ├── forge-start/                  # ORCHESTRATORE: lifecycle, routing, gate, resume, audit
│   │   ├── SKILL.md
│   │   └── references/  lifecycle.md (fasi, gate, file di stato, GLOSSARIO del pack) ·
│   │                    audit-mode.md · chat-only-mode.md                                         (3)
│   ├── forge-discovery/              # LA PIÙ IMPORTANTE
│   │   ├── SKILL.md
│   │   └── references/  research-protocol.md · question-bank.md · domain-modeling.md ·
│   │                    calculations-protocol.md · requirements-guide.md ·
│   │                    compliance-questionnaire.md · expert-review-checklist.md                  (7)
│   ├── forge-architecture/
│   │   ├── SKILL.md
│   │   └── references/  stack-profiles.md · decision-matrix.md · platform-notes.md ·
│   │                    data-and-retention.md · threat-modeling.md (STRIDE/LINDDUN → ASVS/MASVS) ·
│   │                    crypto-and-keys.md · evidence-integrity.md · sync-options.md ·
│   │                    dev-environment-check.md                                                  (9)
│   ├── forge-build/
│   │   ├── SKILL.md
│   │   └── references/  slicing-and-tdd.md · secure-coding.md · accessibility-and-i18n.md ·
│   │                    traceability.md                                                           (4)
│   ├── forge-compliance/
│   │   ├── SKILL.md
│   │   └── references/  applicability-engine.md · document-generation.md · runtime-verification.md (3)
│   └── forge-release/
│       ├── SKILL.md
│       └── references/  macos.md · windows.md · linux.md · ios.md · android.md · web-pwa.md ·
│                        ci-github-actions.md · store-submission.md · sbom-and-licences.md ·
│                        updates-and-crash-reporting.md · user-docs.md                             (11)
│
├── references/                       # SHARED
│   ├── dod/      feature.md · phase-discovery.md · phase-architecture.md · phase-build.md ·
│   │             phase-hardening.md · phase-release.md · maturity-prototype.md ·
│   │             maturity-mvp.md · maturity-production.md                                         (9)
│   ├── domain-packs/  _template.md · fire-investigation.md · workplace-safety-inspection.md ·
│   │                  food-safety-haccp.md · emergency-medical-field.md ·
│   │                  field-service-management.md                                                 (6)
│   └── laws/     README.md (lettura, disclaimer, freshness) · index.md · triggers.md              (3)
│                 eu/ (12) · it/ (4) · us-federal/ (4) · us-states/ (7) · uk/ (5) · ch/ (1) ·
│                 ca/ (4) · row/ (7) · sectors/ (25) · cross-cutting/ (9)                          (78)
│
├── templates/    prd.md · domain-brief.md · glossary.md · assumptions.md · adr.md ·
│                 threat-model.md · dpia.md · ropa.md · privacy-policy.md · cookie-notice.md ·
│                 eula-tos.md · accessibility-statement.md · accessibility-conformance-report.md ·
│                 ai-transparency-notice.md · security-policy-vdp.md · incident-runbook.md ·
│                 retention-schedule.md · compliance-matrix.md · traceability.csv · test-plan.md ·
│                 release-checklist.md · user-manual.md · release-notes.md ·
│                 third-party-notices.md                                                           (24)
│
├── scripts/      forge_init.py · forge_status.py · applicability.py · dod_check.py ·
│                 traceability_check.py                                                            (5)
│
└── showcase/     SHOWCASE.md · compliance-matrix-excerpt.md · dod-mvp-report.md ·
                  sample-dpia-excerpt.md                                                           (4)
```

### 2.1 Budget

| Voce | File |
|---|---|
| Radice | 3 |
| Riferimenti locali delle skill | 37 |
| DoD | 9 |
| Domain pack | 6 |
| Leggi (3 indici + 78 file) | 81 |
| Template | 24 |
| Script | 5 |
| Showcase | 4 |
| **Totale non-SKILL.md** | **169 / 200** |
| Margine | 31 file (≈ 25 domain pack futuri da 1 file + ricambi) |

Regole di budget (in `MAINTENANCE.md`, verificate da `preflight_agensi.py`):
- tetto operativo **190 file** e **3 milioni di caratteri** (limite Agensi: 200 / 6M);
- ogni nuovo domain pack = **1 file**;
- nuova legge = preferibilmente **sezione** di un file esistente del gruppo, non file nuovo.

Nota: con ~170 file l'upload va fatto **dal sito** (l'upload dall'agente ha un limite di 100 file, CP0 §1.3).

### 2.2 File di legge previsti (78)

- **eu/ (12):** gdpr · eprivacy · ai-act · cyber-resilience-act · product-liability-directive · accessibility-act-en301549 · nis2 · eidas2 · data-act (+ Data Governance Act se rilevante) · digital-services-act · digital-content-and-consumer-rights · general-product-safety (da verificare se serve, altrimenti si accorpa)
- **it/ (4):** codice-privacy-garante · legge-ia · legge-stanca-agid · cad
- **us-federal/ (4):** ftc-act-section-5 · coppa · ada-section-508 · esign-ueta
- **us-states/ (7):** ccpa-cpra · state-privacy-comparison · state-ai-laws · childrens-design-laws · biometric-laws · health-data-laws · breach-notification
- **uk/ (5):** uk-gdpr-dpa-duaa · pecr · equality-act · psti · online-safety-act
- **ch/ (1):** nfadp · **ca/ (4):** pipeda · quebec-law-25 · provincial-and-reform-status · accessibility-aca-aoda
- **row/ (7):** brazil-lgpd · australia-privacy-act · japan-appi · singapore-pdpa · india-dpdp · korea-pipa · china-pipl
- **sectors/ (25):** forensics 6 (digital-evidence-principles, iso-forensics-and-17025-scope, nfpa-921-1033-scope, us-evidence-admissibility, cjis, eu-it-criminal-procedure-and-led) · health 7 (eu-mdr-mdcg, iec-62304-family-scope, fda-samd-cds, hipaa, ehds, medical-device-decision-tree, 21-cfr-part-11) · finance 6 (dora, psd2-psd3-psr, pci-dss-scope, glba, sox, aml) · food-and-work 6 (eu-food-law-haccp, fsma-food-traceability, eu-osh-framework, it-dlgs-81-2008, osha-recordkeeping, uk-hse-riddor)
- **cross-cutting/ (9):** oss-licensing · export-control (EAR + EU dual-use + sanctions) · app-store-apple · app-store-google-play · app-store-microsoft · security-standards-owasp · security-standards-frameworks (NIST SSDF, CSF 2.0, CISA SbD, ISO 27001, SOC 2, ETSI EN 303 645) · accessibility-wcag-mapping · sbom-expectations

Elenco definitivo e accorpamenti al CP3 (ogni taglio motivato in `DECISIONS.md`).

---

## 3. Layout del repository (fuori dall'upload)

```
Vertical-Forge/                      # repo git
├── pack/vertical-forge/             # ← SOLO questo va nello ZIP (allowlist in package.py)
├── src/                             # sorgenti machine-readable (JSON): dod/*.json, triggers.json,
│                                    #   laws-index.json (generato dai metadata dei file di legge)
├── tools/                           # strumenti maintainer (stdlib Python, offline):
│   ├── build_embedded.py            #   inietta src/*.json negli script buyer-facing (blocchi marcati)
│   ├── validate_kb.py · check_freshness.py · preflight_agensi.py · package.py
├── tests/                           # unit test di scripts/ e tools/
├── evals/                           # evals.json, run with/without, RESULTS.md
├── listing/                         # testi del listing, screenshot, deal
├── research/                        # CP report, piani
├── MAINTENANCE.md                   # routine mensile (solo maintainer)
└── CLAUDE.md · DECISIONS.md · TASKS.md · PROMPT-vertical-forge.md
```

- `dod/*.json` (brief §7) vivono in `src/` e vengono **incorporati** in `dod_check.py`; i `.md` del DoD vanno nell'upload. `build_embedded.py` genera anche il blocco dati di `applicability.py` dall'indice delle leggi.
- `preflight_agensi.py` controlla anche che i blocchi incorporati siano **aggiornati** rispetto a `src/`.
- `check_freshness.py` resta maintainer-only; per il compratore la data `last_verified` più vecchia la stampa `applicability.py` (dato incorporato).

---

## 4. Le 6 skill: frontmatter esatto

Lunghezze verificate con script (limite standard 1.024 caratteri). Nessuna contiene link, `curl`, `fetch`, `sudo`, `base64` né frasi a rischio injection.

### 4.1 `forge-start` (orchestratore)

```yaml
---
name: forge-start
description: Start here to take professional, niche or regulated software from idea to signed release. Runs the full lifecycle - domain discovery, specification, architecture, build with Definition of Done gates, compliance across EU, US, UK and other jurisdictions, and signed desktop, mobile and web releases - and stops for user approval at three gates. Use when the user wants to build an app for a profession or industry ("an app for fire investigators", "software for my clinic, lab or restaurant"), asks to take an idea to release, wants regulated or compliance-ready software, says "resume" in a project with a .forge folder, or asks to audit an existing codebase for release and compliance readiness. Not for quick code fixes, simple websites without personal data, or legal advice.
license: Proprietary - licensed to the buyer through Agensi
metadata:
  pack: vertical-forge
  version: "1.0"
---
```

### 4.2 `forge-discovery`

```yaml
---
name: forge-discovery
description: Turns a vague software idea into an unambiguous, testable specification grounded in the real domain. Researches the profession, its standards, regulators, terminology and incumbent tools with cited sources; runs a short adaptive interview in rounds of at most five questions; builds the glossary and domain model; gives every formula a source, units, valid ranges and test vectors; writes user stories with Given/When/Then criteria and requirement IDs; records assumptions; and fills the compliance profile. Use when the user describes a new app idea, asks for a PRD or specification, says the requirements are unclear, describes an industry workflow, or before any architecture work starts. Ends at the specification approval gate.
---
```

### 4.3 `forge-architecture`

```yaml
---
name: forge-architecture
description: Designs and documents the architecture of a specified product. Picks the stack from two tested profiles with a decision matrix and records every deviation as an ADR; designs the data model with retention and deletion, encryption at rest and key management, local-first storage with optional sync, backup and export, audit logging and tamper-evident evidence handling; and produces a STRIDE or LINDDUN threat model mapped to OWASP ASVS and MASVS levels. Use after the specification is approved, or when the user asks which stack to choose, how to store sensitive data offline, how to design sync, or how to make records tamper-evident. Ends at the architecture approval gate.
---
```

### 4.4 `forge-build`

```yaml
---
name: forge-build
description: Builds an approved product in vertical feature slices. Applies test-driven development to the domain core with the calculation test vectors as mandatory tests, keeps requirement-to-test-to-evidence traceability current, builds in WCAG 2.2 AA accessibility, complete i18n and secure coding rules, rechecks the compliance profile after each feature, and runs the Definition of Done check per feature, per phase and per maturity level (prototype, MVP, production). Use when implementing features of a project that passed the architecture gate, when the user asks whether a feature or release candidate is done, or to run a Definition of Done check.
---
```

### 4.5 `forge-compliance`

```yaml
---
name: forge-compliance
description: Finds which laws, regulations and standards apply to a software product and drafts the compliance documents. Covers the EU and Italy, US federal and state law, the UK, Switzerland, Canada, Brazil, Australia, Japan, Singapore, India, South Korea and China, plus forensics, health, finance, food safety and workplace safety rules. Produces a compliance matrix with triggers, obligations, controls and evidence, and drafts a DPIA, records of processing, privacy policy, terms or EULA, accessibility statement, AI transparency notice, vulnerability disclosure policy, incident runbook and retention schedule. Use when the user asks whether GDPR, HIPAA, CCPA, the AI Act, the Cyber Resilience Act, accessibility law or app store privacy rules apply, or needs these documents. Informational drafts, not legal advice.
---
```

### 4.6 `forge-release`

```yaml
---
name: forge-release
description: Packages, signs and ships a finished app. Covers macOS signing, notarization and stapling; Windows code signing and SmartScreen reputation; Linux packages; iOS and Android store builds; PWA deployment; GitHub Actions release pipelines that reference secrets by name only; store submission checklists with privacy labels, Data safety and account deletion; SBOM, licence compatibility and third-party notices; signed auto-updates, release notes and the user manual. Use when the user wants installers, code signing or notarization, an App Store, Google Play or Microsoft Store submission, a CI release pipeline, or a release candidate review. Ends at the release approval gate after the production Definition of Done check.
---
```

Note:
- Solo `forge-start` porta `license` e `metadata` (versione del pack); le altre restano minime.
- Le description saranno ritarate al CP5 in base alle evals di triggering (inclusa l'eval "NON deve attivarsi").

---

## 5. Domain pack

Confermo i 5 del brief, un file ciascuno (≈ 300–600 righe, con indice), formato definito da `_template.md`:

| Pack | Perché | Note di scope |
|---|---|---|
| fire-investigation | caso IGNIS; lezioni L1–L11 | NFPA 921/1033 **descritti, mai riprodotti**; edizione vigente con data (es. 1033-2027 da verificare); metodo scientifico, catena di custodia, Fourth Amendment, spoliation, CJIS, FIPS 140 |
| workplace-safety-inspection | serve allo showcase | OSHA 1904, Direttiva 89/391, D.Lgs. 81/2008, RIDDOR; firme, foto con GPS/ora |
| food-safety-haccp | clienti ristorazione; eval "HACCP bar italiano" | Reg. 178/2002, 852/2004, FSMA (Food Traceability Rule, data di compliance da verificare), UK FSA |
| emergency-medical-field | eval "medical-adjacent" | **solo documentazione e formazione**; confine esplicito: niente supporto decisionale clinico senza percorso MDR/FDA |
| field-service-management | tradespeople, preventivi, fatture | SDI/FatturaPA, stato ViDA, puntatori sales tax USA |

Roadmap (aggiornamenti futuri, 1 file ciascuno): warehouse/WMS e tracciabilità lotti, building/property inspection, veterinary practice, legal case management, agri-food traceability. Si promettono nel listing **solo** quelli che la routine di manutenzione può sostenere (decisione al CP6).

---

## 6. Profili di stack (decisione E)

Il default diventa **una scelta tra due profili**, fatta in `forge-architecture` con una checklist corta (competenze del team, toolchain disponibile, RAM/disco, superficie d'attacco, dimensione binari, maturità mobile per camera/audio/GPS):

| | Profilo **N** — "native shell" | Profilo **W** — "web stack only" |
|---|---|---|
| Per chi | team a suo agio con Rust, macchina capiente | team JS/TS, macchina limitata, consegna rapida |
| Desktop | Tauri 2 + React + TS | Electron + React + TS (hardening obbligatorio: sandbox, contextIsolation, CSP, IPC validato) |
| Mobile | Expo / React Native (o Tauri mobile se la matrice lo giustifica) | Capacitor + stessa UI React |
| Web | PWA dalla stessa UI | PWA dalla stessa UI |
| Comune | monorepo, core di dominio TS puro e testato, SQLite cifrato, i18n ICU, sync opzionale via ADR | idem |

Ogni componente verrà **verificato con fonti e date al CP2** (stato di manutenzione, maturità Tauri mobile, opzioni SQLCipher/keystore, motori di sync), come chiede il brief.

---

## 7. Showcase

### Raccomandazione: **FieldSafe** (come da brief)
App di ispezioni di sicurezza sul lavoro e segnalazione incidenti per aziende UE/UK/USA. Copre il maggior numero di trigger: dati dei dipendenti e possibile monitoraggio, geolocalizzazione, firme elettroniche (eIDAS vs ESIGN/UETA), tre regimi OSH (OSHA 1904, 89/391 + D.Lgs. 81/2008, RIDDOR), accessibilità, store, export control (cifratura), GDPR + UK GDPR + privacy statale USA.

Adattamenti proposti, per il tuo Mac (8 GB) e per i costi zero:
- **Profilo W** (Electron/PWA + Capacitor), come IGNIS.
- MVP = app mobile Android (Capacitor) + revisione desktop come **PWA installabile**; Electron solo se serve.
- "Build firmata su almeno una piattaforma" (DoD MVP) = **APK/AAB Android firmato con keystore proprio** (gratis). La firma macOS Developer ID richiede l'Apple Developer Program a pagamento → solo se ce l'hai già.
- Lingue: EN, IT, DE, ES.
- Cartella: `~/Desktop/fieldsafe-showcase/` (fuori dal progetto: **serve il tuo ok**).

### Alternative
| | Pro | Contro |
|---|---|---|
| **TapLog HACCP**: registri temperature/pulizie/lotti per bar e ristoranti IT/UE/UK/USA | piccolo, veloce, vicino ai tuoi clienti; usa il pack food-safety | meno trigger (niente firme, pochi dati personali); meno "internazionale" |
| **TradeDesk**: preventivi, interventi e fatture per artigiani UE/UK/USA | e-invoicing (SDI, ViDA), pagamenti, dati clienti | molto specifico sul fisco; rischio di promettere troppo su regole tributarie |

---

## 8. Piano CP2–CP6 con stime

Unità di stima: **sessione** = una sessione lunga dell'agente (con eventuale compattazione). Tempo tuo = revisione al checkpoint.

| CP | Contenuto | Output principali | Stima agente | Tempo tuo |
|---|---|---|---|---|
| **CP2a** *(proposta di split)* | 6 SKILL.md, 37 riferimenti locali, lifecycle + glossario, DoD (9 md + JSON in `src/`), 24 template; prima versione di `validate_kb.py` e `preflight_agensi.py` | skill complete, validate + preflight verdi | 2–3 | 1 h |
| **CP2b** *(proposta di split)* | `_template.md` + 5 domain pack con fonti e test vector; verifica fonti stack (§6) | pack di dominio, `stack-profiles.md` verificato | 2 | 45 min |
| **CP3a** | Leggi UE + Italia (16 file) | file + tabella di verifica | 2 | 45 min |
| **CP3b** | USA federale + stati (11 file, tabelle comparative statali) | file + tabella | 2 | 45 min |
| **CP3c** | UK, CH, CA, resto del mondo (17 file) | file + tabella | 2 | 45 min |
| **CP3d** | Settori (25) + cross-cutting (9) + `triggers` + motore di applicabilità + test | file + tabella + test | 3 | 1 h |
| **CP4** | 5 script buyer + 5 tool maintainer, test unitari, `build_embedded.py`, punteggio preflight | test verdi, score stimato | 2 | 30 min |
| **CP5** | ≥ 12 evals con/senza skill (via workflow `skill-creator`), iterazioni; FieldSafe fino a MVP | `evals/RESULTS.md`, `showcase/` | 4–5 | 2 h (incluso provare l'app) |
| **CP6** | **ri-verifica legale** dei file con `last_verified` > 30 giorni, ZIP + manifest, listing, deal, report finale | ZIP, `listing/`, report | 2 | 1 h + invio su Agensi |
| **Totale** | | | **≈ 21–23 sessioni** | **≈ 8–9 h** |

Rischi di piano:
- **Freschezza legale**: il criterio §16 chiede `last_verified` ≤ 30 giorni al packaging. Se tra CP3a e CP6 passano più di 30 giorni, il CP6 include una ri-verifica (già nella stima, può crescere).
- **Evals costose**: 12 prompt × 2 esecuzioni complete. Se il costo è un problema, possiamo ridurre a 12 × 1 con skill + 6 × 1 senza, per le metriche principali (decisione al CP5).
- **Test reale su Agensi** possibile solo dopo il go-live (CP0 §3.2): prima testiamo in locale simulando i vincoli (script isolati, path dalla radice del pack). Dopo la pubblicazione: test di caricamento gratuito della propria skill, poi eventuale update 1.1.
- **Scan non pubblico**: il primo upload è l'unica misura vera; il preflight è una stima.

---

## 9. Domande per te

1. **Nome** — slug liberi su Agensi il 2026-11-28 (pagina 404, verifica definitiva solo al submit; nomi ≤ 60 caratteri):
   - **A. "Vertical Forge: Regulated Apps from Idea to Signed Release"** (58) — marchio distintivo; "forge" però è già usato da altre skill (Project Forge, Forge Spec, InsightForge…).
   - **B. "Regulated App Builder: Spec, Compliance and Signed Release"** (58) — descrittivo, più cercabile ("app builder", "compliance").
   - **C. "Compliant App Studio: Domain Spec to Signed Release"** (51) — via di mezzo.
   Le skill interne restano `forge-*` in ogni caso (le vede solo l'agente).
2. **Showcase**: FieldSafe con gli adattamenti di §7? E mi autorizzi a creare `~/Desktop/fieldsafe-showcase/` al CP5?
3. **Apple Developer Program**: ce l'hai? (Se no, la build firmata dell'MVP sarà Android, gratis.)
4. **Split del CP2** in CP2a + CP2b con stop separati?

Nuovi concorrenti emersi controllando i nomi (2026-11-28): *Staged Build Kit: Spec to Shipped Web or Desktop App* ($19, Agents & Orchestration, 0 recensioni), *Project Forge* (gratis), *Forge Spec* ($5). Nessuno copre compliance o domini regolati.

## Fonti (2026-11-28)
- https://www.agensi.io/skills?q=forge · https://www.agensi.io/skills?q=vertical · https://www.agensi.io/skills?q=compliant%20app%20builder · https://www.agensi.io/skills?q=regulated%20software · https://www.agensi.io/skills?q=spec%20to%20ship
- Pagine slug candidati (404): https://www.agensi.io/skills/vertical-forge · https://www.agensi.io/skills/regulated-app-builder · https://www.agensi.io/skills/compliant-app-studio
- https://www.agensi.io/skills/staged-build-kit-spec-to-shipped-web-or-desktop-app · https://www.agensi.io/skills/project-forge · https://www.agensi.io/skills/forge-spec-technical-design-before-anyone-codes
- Vincoli Agensi e standard: vedi fonti di `research/CP0-report.md`
