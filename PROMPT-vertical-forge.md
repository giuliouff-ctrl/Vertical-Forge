# Mission brief — "Vertical Forge": a skill pack for building professional, regulation-aware custom software

> Working name: **Vertical Forge** (`vertical-forge`). You will propose final names at Checkpoint 1.

---

## 0. Who you are working for and how we work together

- I am Giulio Bertini, a developer and freelancer based in Italy. **Talk to me in Italian.** Write **every file of the skill pack in English**, because the product targets an international market. The skill must answer its end users in their own language.
- My machine is a Mac M1 (Apple Silicon). Anything that cannot run or be tested here (Windows signing, Windows/Linux builds) goes through CI (GitHub Actions) and you document it.
- Work **in phases with checkpoints** (section 13). At every checkpoint, stop and give me a short report in Italian covering what you did, the decisions you made and why, open questions, and the next step. Wait for my "ok" before continuing.
- Use web search and web fetch extensively. Any fact about laws, standards, marketplace rules or tool behaviour that can change must be **looked up, cited and dated**. Never rely on memory alone.
- When something is ambiguous and cheap to change, decide, write the decision in `DECISIONS.md` and move on. When it is expensive or hard to reverse, ask me.

---

## 1. Goal

Build, test and package a **skill pack** for sale on **Agensi (agensi.io)** as a **one-time purchase at $17.99** (future updates included for buyers, per Agensi's model). Agensi is a curated marketplace for skills that follow the open SKILL.md standard, used by Claude Code, Cursor, Codex CLI, Gemini CLI and 20+ other agents.

The pack teaches any coding agent to take a **professional, niche, often regulated software product from idea to signed release**:

1. structured domain discovery and specification,
2. architecture and stack selection,
3. build with **Definition of Done** gates,
4. legal and regulatory compliance across **EU and non-EU jurisdictions**,
5. generation of compliance documents,
6. packaging, code signing, notarization and distribution (desktop, mobile, web).

**Reference case.** With Claude Code I built a desktop + mobile app for arson (fire) investigation, internally called IGNIS. It targets US public and private/insurance investigators, works in English and Italian, keeps data local with a mobile app for the scene, and includes 2D scene sketching, fire dynamics calculations, maps, GPS and weather. **The main pain point was specification and domain understanding**: unclear requirements, rework, and sector standards discovered late. **Discovery and domain modeling must therefore be the strongest part of the pack.**

**Success criteria**
- (a) It passes Agensi's security scan with a score as close to 100 as possible, and passes human review the first time.
- (b) Buyers get exactly what the listing promises, because paid skills carry a money-back guarantee. Never over-promise.
- (c) Evals show it is measurably better than the same agent without the skill.
- (d) The legal content is careful, sourced and dated, and has a clear update process, so buyers keep getting value from updates and leave good reviews.

---

## 2. Decisions already made (do not re-ask)

| Topic | Decision |
|---|---|
| Pricing model | **One-time purchase, $17.99.** Buyers get future updates (legal updates, new domain packs). At CP6 you only suggest a launch deal, not a different price. |
| Listing format | **One skill pack** (single listing, several skills inside). |
| Agent compatibility | **All agents** via the standard SKILL.md format. Claude Code-specific extras (subagents, slash commands) are **optional** add-ons and never required. |
| Market | International. US and EU covered with equal depth. |
| Scope of the skill | **Idea → release**: discovery, specs, architecture, code, tests, compliance, signed installers. |
| Domain scope | **Generalist core + pluggable domain packs**. |
| Autonomy | The agent stops **only at critical gates**: specs approval, architecture approval, release approval. Everything else is autonomous and logged. |
| Stack | **Adaptable default.** A recommended stack is used unless the project justifies a change in a written ADR. |
| Target platforms | macOS, Windows, Linux, iOS, Android, Web/PWA. |
| Distribution | **Complete**: code signing, Apple notarization, Windows signing, store submission guides, CI release pipeline. |
| Data | **Local-first** with encryption at rest and **optional sync** (device-to-device or server). |
| Definition of Done | **Three levels**: per feature, per phase, per product maturity (prototype / MVP / production). Each has human-readable checklists and machine-checkable rules with a verification script. |
| Jurisdictions | EU + Italy; US federal + states; UK, Switzerland, Canada; rest of world (Brazil, Australia, Japan, Singapore, India, South Korea, China). |
| Sector packs | Forensics/investigations; health/emergency; finance/payments; food safety + occupational safety. |
| Cross-cutting | OSS licences + SBOM; export control; app store policies; security standards. |
| Compliance documents | **All**: DPIA/PIA, record of processing (RoPA), privacy policy, EULA/ToS, threat model, SBOM, accessibility statement, plus others the applicability engine requires. |
| Proof of value | **Evals (with vs without the skill) + a full showcase example.** |
| Showcase example | Something **international** (section 12). |
| Execution | Phases with checkpoints. |

---

## 3. Checkpoint 0: research before writing anything

Research the following, then write `research/CP0-report.md`. That folder is a working folder and is never part of the upload. Every claim in the report needs a source URL and the date you checked it.

1. **Agensi creator documentation.** Read everything linked from the creator docs, especially "Package your skill", "Format and Reference", "Pricing your skill", "Create a bundle", "Review and approval", the security scan article and the security policy. Determine exactly:
   - ZIP structure for a **skill pack**: how the main SKILL.md and nested skills are laid out and declared;
   - required and optional frontmatter fields;
   - size limits, allowed file types, and how `scripts/` are treated;
   - listing fields: title, descriptions, "the problem", "why this beats prompting", example session, screenshots, requirements, permissions;
   - how **updates and versioning** work for one-time purchases (how buyers receive new versions), and whether updates are re-reviewed automatically.

   Facts I already found, for you to **verify, not trust**:
   - Every listing is security-scanned, checked by AI and approved by a human.
   - The 8 scan checks are file structure, file types, dangerous commands, secrets, environment harvesting, network access, obfuscation and prompt injection.
   - Score is 0–100: −20 per failed check, −5 per warning.
   - Warnings are triggered by curl, fetch, file writes, sudo and base64.
   - Executables (.exe, .dll, .jar, .wasm) fail. So do `os.system`, `shell=True`, `chmod 777`, deleting from root paths, piping a download into a shell, network calls combined with reading local data, and phrases like "ignore previous instructions", "do not tell the user" or "secretly".
   - Listings that link to outside websites go to human review.
   - Creators keep 70%. Pricing can be free, one-time or monthly/yearly subscription.
2. **The SKILL.md open standard** (Agent Skills specification) and Anthropic's **current** Claude Code documentation on skills, plugins, subagents, slash commands and hooks: frontmatter constraints (name format and length, description length), progressive disclosure, and how bundled files are referenced.
3. **Cross-agent compatibility.** For Cursor, Codex CLI, Gemini CLI and GitHub Copilot, find where each loads skills from, whether it supports nested skills, scripts and references, and what degrades.
4. **The competitive landscape on Agensi.** Look at the best skills in Legal & Compliance, Frontend & Web Apps, Mobile Development, Agents & Orchestration and Code Quality. Note their listing quality, pricing and reviews, and check whether an "idea-to-release + compliance" skill already exists. Identify the gap we fill.
5. **IGNIS lessons.** Ask me for the local path of the IGNIS repo. If I provide it, extract lessons (what caused rework, which domain standards surfaced late) into the report.

**Stop at CP0** and report.

---

## 4. Hard rules for every file that goes into the upload ZIP

These exist to pass the Agensi scan and human review. They apply to markdown as well as scripts.

1. **No executables or binaries** (.exe, .dll, .jar, .wasm, compiled artifacts, packaged apps). Text files only, plus images used by the listing if allowed.
2. **Scripts must be Python 3 standard library only.** They read and write only inside the user's project directory, and **make no network calls at all**. No `os.system`, no `subprocess(..., shell=True)`, no `eval`/`exec`, no `chmod 777`, no deleting outside the project, no reading environment variables, no base64 or encoded blobs, no obfuscation. If a script must invoke a tool, use `subprocess.run([...])` with an argument list. Better still, have the script **print the command for the agent to run**.
3. **No secrets**, tokens, keys or example credentials that look real. Use obvious placeholders like `<YOUR_TEAM_ID>`.
4. **Wording.** Phrases that read as prompt injection are forbidden even in legal or educational context: "ignore previous instructions", "do not tell the user", "secretly", "hide from the user", "bypass". Phrase rules positively, for example "Always show the user…". Prefer transparency language everywhere.
5. **Minimise warning triggers in markdown.** Avoid unnecessary `curl`, `fetch`, `sudo` and `base64` in examples. When installation commands are needed, reference official package managers and official docs pages rather than piped install scripts.
6. **External links.** Allowed inside reference files (law sources are essential). Keep them out of listing text except where required, because they force extra human review. Every link goes to an official source.
7. **Disclaimer.** The main SKILL.md, the compliance skill and the legal index carry a short, clear notice: the content is informational, is not legal advice, may be outdated, and should be confirmed with a qualified professional in the relevant jurisdiction before relying on it.
8. **Copyright.** Laws and regulations may be summarised and quoted briefly. **Standards (ISO, IEC, NFPA, EN, ASTM, PCI DSS, etc.) are copyrighted.** Describe their scope, the topics they cover and what a product must evidence, and point to the official purchase or reading page. Never reproduce their text, tables or formulas verbatim.
9. Build `scripts/preflight_agensi.py` (section 9) and run it before every checkpoint from CP2 onward. Aim for zero failures and as few warnings as possible.

---

## 5. Pack architecture (proposal to refine at Checkpoint 1)

```
vertical-forge/                      ← upload root (ZIP this folder)
├── SKILL.md                         ← orchestrator: lifecycle, routing, gates, disclaimer
├── README.md                        ← buyer-facing: what it does, install per agent, quick start
├── CHANGELOG.md                     ← semver, dated; legal updates listed separately
├── LEGAL-UPDATES.md                 ← log of every law-file change with date + source
├── skills/
│   ├── forge-discovery/SKILL.md     ← domain intake, research protocol, specs (STRONGEST)
│   ├── forge-architecture/SKILL.md  ← stack choice, ADRs, data model, threat model, sync
│   ├── forge-build/SKILL.md         ← feature slicing, TDD, per-feature DoD, traceability
│   ├── forge-compliance/SKILL.md    ← applicability engine, compliance matrix, document generation
│   └── forge-release/SKILL.md       ← packaging, signing, notarization, CI, stores, SBOM, docs
├── references/
│   ├── lifecycle.md                 ← phases, gates, state files, how skills hand off
│   ├── dod/                         ← DoD checklists (md) + rules (json), section 7
│   ├── discovery/                   ← interview question bank, research protocol, templates
│   ├── stack/                       ← default stack, decision matrix, per-platform notes
│   ├── security/                    ← OWASP ASVS/MASVS mapping, secure-by-design, crypto
│   ├── release/                     ← signing & notarization per OS, store checklists, CI
│   ├── laws/                        ← legal knowledge base, section 8
│   │   ├── index.json
│   │   ├── README.md                ← how to read, disclaimer, freshness policy
│   │   ├── eu/  it/  us-federal/  us-states/  uk/  ch/  ca/  row/
│   │   ├── sectors/ forensics/  health/  finance/  food-and-work/
│   │   └── cross-cutting/ oss-licensing/  export-control/  app-stores/  security-standards/  accessibility/
│   └── domain-packs/
│       ├── _template/               ← how to author a new domain pack
│       └── <pack>/                  ← one folder per pack (section 6.2)
├── templates/                       ← PRD, ADR, threat model, DPIA, RoPA, privacy policy, EULA,
│                                       accessibility statement, compliance matrix, traceability,
│                                       test plan, release checklist, user manual skeleton
├── scripts/                         ← stdlib-only Python, section 9
├── evals/                           ← eval prompts + assertions + results summary, section 11
├── showcase/                        ← artifacts (not code) from the showcase project, section 12
└── extras/claude-code/              ← OPTIONAL subagents + slash commands + install notes, section 10
```

Adjust to whatever Agensi's skill-pack format actually requires (CP0 findings). Every skill must also work when the agent loads **only the main SKILL.md** and follows its relative links.

---

## 6. Skill-by-skill specification

### 6.0 Shared conventions (all skills)
- **Project state lives in the target project** under `.forge/`:
  - `state.json`: current phase, maturity target, gate approvals with timestamps;
  - `prd.md`, `glossary.md`, `assumptions.md`, `decisions-log.md`;
  - `compliance-profile.json`, `compliance-matrix.md`;
  - `adr/`, `threat-model.md`, `traceability.csv` (requirement → feature → test → compliance control → evidence);
  - `evidence/`, `docs/compliance/`.
- Every skill starts by reading `.forge/state.json`. If it is missing, it routes to the orchestrator.
- The user's language is detected and used for all conversation and user-facing documents. Code, identifiers and commit messages stay in English unless the user asks otherwise.
- **Critical gates** (stop and get explicit approval): G1 specification approved; G2 architecture approved; G3 release approved. Before each gate, show a one-screen summary plus the list of open risks.
- Everything outside the gates is autonomous. Each autonomous decision is appended to `decisions-log.md` with its reason.

### 6.1 Orchestrator (`SKILL.md` at root)
- The description must trigger reliably on requests like "build me a professional app for X", "custom software for my industry", "make this compliant", "idea to release", "regulated software". Make it specific and a little "pushy", as recommended by Anthropic's skill-authoring guidance.
- Body content: the lifecycle (Discovery → Spec gate → Architecture → Arch gate → Build loop → Compliance pass → Hardening → Release gate → Release → Maintenance), routing to sub-skills, maturity levels, and the disclaimer.
- Keep it under ~400 lines. Everything detailed goes in `references/`.
- It must handle **resuming** a project from `.forge/state.json`, and **adopting an existing codebase** (audit mode: reverse-engineer a PRD, run the compliance profile and DoD check, then produce a gap report).

### 6.2 `forge-discovery` (the most important skill)
This fixes the IGNIS pain point. It must turn a vague idea into an unambiguous, testable specification grounded in the real domain.

1. **Domain research protocol**, run before interviewing the user, using web search when available:
   - identify the profession, its professional bodies and certifications, governing standards, typical workflows, regulators, the legal context of outputs (for example evidence used in court), the terminology, and the incumbent software with its common complaints;
   - output a `domain-brief.md` with sources.
2. **Adaptive structured interview**, built from a question bank in `references/discovery/question-bank.md`:
   - categories: users and roles, jobs-to-be-done, workflows step by step, data captured, calculations, outputs/reports, environment (offline? field? gloves? sunlight?), devices, integrations, jurisdictions and customers, data sensitivity, AI features, money flows, minors, scale, budget and deadline;
   - ask in rounds of at most 5 questions, offering multiple-choice options where the agent's tooling allows;
   - skip questions already answered by the domain brief;
   - target 15–30 questions in total, never a wall of 50.
3. **Domain model**: entities, relationships, lifecycle states, invariants. Put it in `glossary.md` (term → definition → source) and `prd.md`.
4. **Calculations and domain logic**: every formula gets a cited source (paper, standard section or textbook), units, valid ranges and **test vectors** (input → expected output from an authoritative worked example). No formula enters the PRD without a source. If none is found, it is flagged as an open risk.
5. **Requirements**:
   - user stories with Given/When/Then acceptance criteria, MoSCoW priority, and maturity tag (prototype/MVP/production);
   - non-functional requirements: offline, performance, accessibility, i18n, security, retention;
   - each requirement gets an ID used in `traceability.csv`.
6. **Assumptions and unknowns** live in `assumptions.md`, each with an owner and a way to validate it. Propose a "domain expert review" checklist the user can hand to a real practitioner.
7. **Compliance profile questionnaire**: feeds `forge-compliance` and produces `compliance-profile.json` (section 8.4).
8. **Spec gate G1**: show the PRD summary, top risks and open assumptions, then get approval.
9. **Domain packs**: `references/domain-packs/_template/` defines the pack format: overview, roles, workflows, entities, standards (described, not reproduced), regulations, calculations with sources and test vectors, report formats, interview add-on questions, pitfalls, and sources with dates. Ship these packs:
   - `fire-investigation`: seeded from IGNIS lessons. Cover the NFPA 921/1033 scope, the scientific method in fire investigation, evidence handling and the US context;
   - `workplace-safety-inspection`: needed by the showcase;
   - `food-safety-haccp`;
   - `emergency-medical-field`: scope limited to documentation and training tools, with a clear boundary that it is not clinical decision support unless the user goes through the MDR/FDA path;
   - `field-service-management`: tradespeople, quotes, invoices, including e-invoicing notes such as the Italian SDI/FatturaPA, EU ViDA status and US sales tax pointers.

   CP1 may add or remove packs if justified.

### 6.3 `forge-architecture`
- **Default stack** (verify each is current and maintained at build time; write an ADR for any change):
  - monorepo with a shared TypeScript domain core (pure, fully unit-tested, no I/O);
  - desktop: **Tauri 2** (Rust shell) + React + TypeScript;
  - mobile: **Expo / React Native**, or Tauri mobile if research shows it is mature enough. Decide via the matrix;
  - web: PWA from the same React UI;
  - storage: SQLite with encryption at rest (e.g. SQLCipher or the platform keystore for keys);
  - sync: optional, evaluated from current options such as CRDT-based or SQLite-sync engines, chosen by ADR;
  - i18n: ICU message format from day one;
  - testing: unit (domain core), integration, E2E (desktop + web), mobile E2E per current best tools.
- `references/stack/decision-matrix.md`: when to deviate (e.g. heavy GIS, real-time 3D, hardware integration, enterprise SSO, multi-tenant cloud) and to what.
- Outputs:
  - ADRs;
  - data model with retention and deletion design;
  - **threat model** (STRIDE or LINDDUN for privacy), mapped to OWASP ASVS / MASVS levels per maturity;
  - key management;
  - audit logging design. For forensic or evidential products: tamper-evident logs, hashing of evidence files, chain-of-custody records, trusted timestamps;
  - backup, restore and export (data portability).
- **Architecture gate G2.**

### 6.4 `forge-build`
- Slice work into vertical features in priority order, using the per-feature DoD (section 7).
- TDD for the domain core, with the calculation test vectors from discovery as mandatory tests.
- Keep `traceability.csv` updated with every feature.
- Accessibility (WCAG 2.2 AA target), i18n completeness checks and secure coding rules are built in, not bolted on.
- Regular "compliance pass" hooks: after each feature, check whether new data or behaviour changes the compliance profile.

### 6.5 `forge-compliance`
- Runs the **applicability engine** (section 8.4). It produces `compliance-matrix.md`: law/standard → why it applies (trigger) → obligations → technical controls → where implemented (file/feature) → evidence → status.
- **Generates the compliance documents** from `templates/`, filled with project specifics: DPIA/PIA, RoPA, privacy policy, cookie/tracking notice if relevant, EULA/ToS, threat model summary, SBOM, accessibility statement/VPAT-style report, AI transparency notice if AI is used, security policy and vulnerability disclosure (CRA-relevant), incident/breach response runbook, and data retention schedule.
- Every generated document carries a header: "Draft generated by software. Review by a qualified professional before use. Based on law files last verified on <date>."
- **Runtime verification rule.** Before relying on any law file for a real project, re-check it against the official source with web search when available. If no web access is available, show the user each file's `last_verified` date and note the risk in the matrix.

### 6.6 `forge-release`
- Packaging per platform:
  - macOS: .app/.dmg, Developer ID signing, hardened runtime, notarization and stapling;
  - Windows: MSI/NSIS, code signing per the current Microsoft options (research current requirements for SmartScreen reputation and cloud signing services);
  - Linux: AppImage/.deb/.rpm/Flatpak as chosen;
  - iOS/Android: store builds;
  - Web: PWA deployment.
- **CI pipeline** (GitHub Actions) templates for build, test, sign and release across OSes, with secrets referenced only by name.
- Store submission checklists: Apple App Review Guidelines, Google Play policies (Data safety form, target API level), Microsoft Store. Include privacy nutrition labels and data safety mapping generated from the compliance profile.
- SBOM generation (CycloneDX or SPDX), licence compatibility check and third-party notices file.
- User manual, admin guide, release notes, versioning policy, update mechanism (auto-update signing), crash reporting with privacy controls.
- **Release gate G3**: run the production-level DoD check and show results.

---

## 7. Definition of Done system

- Three levels, each as a **markdown checklist** for humans **and** a **JSON rule file** for scripts:
  - `references/dod/feature.md` + `feature.json`;
  - `references/dod/phase-discovery|architecture|build|hardening|release.md` + `.json`;
  - `references/dod/maturity-prototype|mvp|production.md` + `.json`.
- Each rule has: `id` (e.g. `DOD-MVP-SEC-003`), `title`, `level`, `category` (functional, quality, security, privacy, accessibility, i18n, legal, docs, release, ops), `check_type` (`automated` | `evidence` | `manual`), what to check, pass criterion, and evidence path pattern.
- **Maturity levels are cumulative**: production ⊃ MVP ⊃ prototype. Suggested defaults, configurable in `.forge/dod-config.json`:
  - **Prototype**: core flows demoable; domain calculations tested with test vectors; no real personal data; known gaps listed.
  - **MVP**: all Must stories accepted; domain core coverage ≥ 80%; no critical/high vulnerabilities in dependencies; encryption at rest; backup/export; WCAG 2.2 AA on core flows; i18n complete for target languages; privacy policy + EULA drafts; SBOM; signed builds on at least one platform.
  - **Production**: everything above, plus all target platforms signed/notarized; full compliance matrix with no "open" items for applicable laws; DPIA if required; threat model reviewed; incident and vulnerability handling process; crash-free smoke tests on every platform; user manual; update mechanism verified; retention/deletion verified; release notes.
- `scripts/dod_check.py` evaluates the rules against `.forge/` and evidence files, prints a pass/fail/needs-evidence table, and writes `.forge/evidence/dod-report-<level>-<date>.md`. Manual items are shown as questions for the user; they never pass silently.

---

## 8. Legal knowledge base

### 8.1 Law file format
One file per instrument (or per tightly related group). Each starts with a metadata block, then fixed sections:

```
id: eu-gdpr
title: General Data Protection Regulation
citation: Regulation (EU) 2016/679
jurisdiction: EU (+ EEA)
type: regulation | directive | statute | rule | guidance | standard
official_source: <official URL: EUR-Lex, Normattiva, eCFR, legislation.gov.uk, Fedlex, Justice Laws, Planalto, etc.>
status: in force | partially applicable | adopted, not yet applicable | proposal/amendment pending
key_dates: [ {date, what} ]
applies_when: [trigger ids from the applicability engine]
last_verified: YYYY-MM-DD
verified_by: web check against official source | secondary source only (flag)
confidence: high | medium | low
```

Then these sections:
1. **Plain-language summary**.
2. **Does it apply?** Scope, territorial reach and thresholds.
3. **Key obligations for software products**, each citing article/section.
4. **Technical controls**: how to implement each obligation in code and architecture.
5. **Evidence**: which artifacts prove compliance.
6. **Documents required**, linked to templates.
7. **Deadlines and phase-in**.
8. **Penalties/enforcement**, briefly.
9. **Common mistakes**.
10. **Related instruments**.
11. **Sources**, with dates.

Keep each file focused, with a table of contents when over ~300 lines. `index.json` lists every file with id, jurisdiction, triggers, status and last_verified.

### 8.2 Coverage
Verify every item, status and date. The list below is the target, not the truth. Add what research shows is missing; drop only with a reason in `DECISIONS.md`.

**EU**
- GDPR
- ePrivacy Directive (cookies/tracking)
- AI Act, including the current status of any amendments or postponements such as the "digital omnibus" proposals
- Cyber Resilience Act: reporting and full-application dates, SBOM and vulnerability handling
- New Product Liability Directive (EU) 2024/2853, covering software, with its transposition deadline
- European Accessibility Act + EN 301 549
- NIS2 (when the customer or product falls in scope)
- eIDAS 2 (electronic signatures, timestamps, EUDI wallet)
- Data Act (connected products, data access/portability, cloud switching)
- Digital Services Act (only when user-generated content or platforms are involved)
- Digital Content Directive 2019/770 and consumer rights rules for selling software
- Data Governance Act only if relevant

**Italy**
- Codice Privacy (D.Lgs. 196/2003 as amended by D.Lgs. 101/2018) and Garante guidance (cookies etc.)
- national AI law (verify its current number, content and status)
- Legge Stanca on accessibility + AgID guidelines
- CAD (D.Lgs. 82/2005) for public-sector customers
- D.Lgs. 81/2008 (in the food-and-work sector pack)
- e-invoicing/SDI (in field-service domain pack)

**US federal**
- FTC Act §5 (unfair/deceptive practices, data security, AI claims)
- COPPA and its current rule
- HIPAA (sector pack)
- ADA (incl. the DOJ Title II web/app accessibility rule) and Section 508
- ESIGN Act (+ UETA at state level)
- GLBA (finance pack)
- CJIS Security Policy for products used by law enforcement (forensics pack)
- Federal Rules of Evidence relevant to digital evidence authentication (e.g. Rules 702, 901, 902(13)/(14)) (forensics pack)
- 21 CFR Part 11 where FDA-regulated records apply
- FDA SaMD / clinical decision support guidance (health pack)
- export control (cross-cutting)

**US states**
- California CCPA/CPRA and its current regulations, including automated decision-making, risk assessments and cybersecurity audits
- a comparison table of all comprehensive state privacy laws in force or adopted (thresholds, rights, sensitive data, opt-outs, universal opt-out signals)
- state AI laws (e.g. Colorado AI Act, current effective date and status) and other state AI/ADMT rules
- children's/age-appropriate design laws
- biometric laws (Illinois BIPA, Texas, Washington)
- Washington My Health My Data and similar health-data laws
- state data breach notification laws (summary table)

**UK**
- UK GDPR + Data Protection Act 2018 as amended by the Data (Use and Access) Act 2025 (verify commencement)
- PECR
- Equality Act 2010 (accessibility)
- Product Security and Telecommunications Infrastructure Act (for connected products)
- Online Safety Act (only if user-generated content)

**Switzerland**: revised FADP (nFADP).

**Canada**: PIPEDA; Quebec Law 25; provincial private-sector laws (Alberta, BC); the current status of federal privacy and AI reform (the former C-27 died). Verify any successor bill. Accessibility (ACA, AODA in Ontario).

**Rest of world**
- Brazil: LGPD
- Australia: Privacy Act 1988 and its recent amendments
- Japan: APPI
- Singapore: PDPA
- India: DPDP Act 2023 and its Rules (verify phased dates)
- South Korea: PIPA
- China: PIPL plus data export rules (short file: when selling into China triggers it)

**Sector packs (`laws/sectors/`)**
- **Forensics/investigations**: chain of custody and digital evidence principles; scope of ISO/IEC 27037/27041/27042/27043 and ISO/IEC 17025 (described, not reproduced); NFPA 921/1033 scope; US evidence admissibility (Daubert/Frye overview); CJIS; EU/Italian criminal procedure angles for digital evidence (e.g. the Italian Budapest Convention implementation, Law 48/2008); privacy rules for law-enforcement processing (EU Directive 2016/680).
- **Health/emergency**: EU MDR 2017/745 and software qualification (MDCG 2019-11 and updates); IEC 62304 / ISO 14971 / IEC 82304-1 scope; FDA SaMD and CDS guidance; HIPAA; EHDS regulation status; health data as special category under GDPR. Include a clear "when your app becomes a medical device" decision tree.
- **Finance/payments**: DORA; PSD2 and PSD3/PSR status; PCI DSS v4.x scope (described); GLBA; SOX relevance; AML angles where software handles payments.
- **Food and work**: Reg. (EC) 178/2002 and 852/2004 (HACCP); FDA FSMA including the Food Traceability Rule and its current compliance date; EU Framework Directive 89/391/EEC; D.Lgs. 81/2008; OSHA (incl. recordkeeping 29 CFR 1904); UK HSE/RIDDOR.

**Cross-cutting (`laws/cross-cutting/`)**
- **OSS licensing**: permissive vs copyleft, network copyleft, licence compatibility matrix, notices obligations, CRA/EO-driven SBOM expectations.
- **Export control**: US EAR encryption (Category 5 Part 2, mass-market and licence exception ENC, self-classification/reporting); EU Dual-Use Regulation 2021/821; sanctions screening basics.
- **App stores**: Apple, Google Play, Microsoft Store, with privacy labels and data safety, account deletion requirements, payment rules and AI-content rules.
- **Security standards** (described, not reproduced): OWASP ASVS / MASVS / Top 10s; NIST SSDF SP 800-218; NIST CSF 2.0; CISA Secure by Design; ISO/IEC 27001:2022; SOC 2; ETSI EN 303 645 for connected products.
- **Accessibility**: WCAG 2.2, EN 301 549, Section 508, plus a mapping to app checks.

### 8.3 Accuracy and research rules (non-negotiable)
- Primary sources first: official journals and legislation databases, regulators' own guidance. Secondary sources (law firm notes, IAPP, etc.) may support interpretation and must be labelled as such.
- **Never invent citations, article numbers or dates.** If something cannot be confirmed, write "UNVERIFIED" and set `confidence: low`.
- Separate "law in force" from "adopted but not yet applicable" and from "proposed". Proposals and pending amendments get their own clearly marked section.
- Quote statutes only briefly. Summarise in your own words. Standards are never quoted (rule 4.8).
- Batch the work by jurisdiction (CP3a–CP3d). At the end of each batch, produce a verification table: file, sources checked, date, confidence, open doubts.

### 8.4 Applicability engine
- `references/laws/triggers.json` defines **triggers**. Examples:
  - `sells_to_eu_consumers`, `eu_establishment`, `processes_personal_data`, `special_category_data`, `health_data`, `biometric_data`, `children_users`, `minors_data`;
  - `law_enforcement_customer`, `public_sector_customer`, `evidential_outputs`;
  - `ai_features`, `ai_high_risk_use_case`, `automated_decisions_significant`;
  - `payments_processing`, `financial_entity_customer`;
  - `connected_product`, `distributed_via_app_store`, `uses_encryption`, `exports_outside_eu_us`, `user_generated_content`, `b2c`, `b2b`;
  - `employee_monitoring`, `location_tracking`, `food_business_customer`, `workplace_safety_records`;
  - `us_state_X_thresholds_met`, …
- `forge-discovery` asks the questionnaire and writes `compliance-profile.json` (trigger → true/false/unknown, with the user's answer as justification).
- `scripts/applicability.py` reads the profile + `index.json` and outputs the list of applicable files, each with the reason. **Unknown** triggers yield "possibly applicable — clarify" items. Both are written into `compliance-matrix.md`.
- Use JSON (not YAML) for all machine-readable files, so stdlib-only scripts can parse them.

### 8.5 Freshness and the update process
- `scripts/check_freshness.py` lists law files whose `last_verified` is older than a threshold (default 90 days; 30 for files with `status` pending/phase-in), plus `key_dates` that passed since last verification.
- `MAINTENANCE.md` (maintainer-only, not needed by buyers but fine to ship) describes the monthly update routine: run freshness, re-verify flagged files, update `LEGAL-UPDATES.md` and `CHANGELOG.md`, bump the version, run preflight, re-upload.
- The orchestrator tells end users the pack version and the oldest `last_verified` date among the files used in their project.

---

## 9. Scripts (`scripts/`, Python 3 stdlib only, offline, project-dir only)

| Script | Purpose |
|---|---|
| `forge_init.py` | Creates `.forge/` skeleton and `state.json` in the target project. |
| `forge_status.py` | Prints phase, gates, maturity target, DoD progress, open risks. |
| `applicability.py` | Section 8.4. |
| `dod_check.py` | Section 7. |
| `traceability_check.py` | Finds requirements with no feature/test, tests with no requirement, controls with no evidence. |
| `check_freshness.py` | Section 8.5. |
| `validate_kb.py` | Validates every law file's metadata and required sections, every DoD JSON, every domain pack, links to templates, `index.json` consistency. |
| `preflight_agensi.py` | Re-implements the 8 Agensi checks locally as pattern scans over the upload folder: structure, file types, dangerous commands, secrets, environment harvesting, network + local read, obfuscation/base64, prompt-injection phrases. It also checks frontmatter validity, broken relative links, file sizes and forbidden folders (`research/`, showcase source code). Prints an estimated score using Agensi's published scoring. |
| `package.py` | Builds the upload ZIP from an allowlist after preflight passes; excludes everything else; writes a manifest with file hashes and the version. |

Every script has `--help`, clear exit codes, unit tests under `tests/` (tests live in the repo but outside the upload), and no third-party imports.

---

## 10. Claude Code extras (optional, `extras/claude-code/`)
- Subagent definitions:
  - `domain-researcher`;
  - `compliance-reviewer`: reviews the compliance matrix independently, without seeing the build reasoning;
  - `qa-verifier`: runs the DoD and tries to break acceptance criteria;
  - `release-engineer`.
- Slash commands: `/forge-start`, `/forge-status`, `/forge-gate`, `/forge-dod <level>`, `/forge-compliance`, `/forge-release`.
- Hooks only if they pass the scan cleanly. Otherwise document them as an opt-in snippet.
- `extras/claude-code/INSTALL.md`: where to copy each file per the current Claude Code docs.
- The core pack must never depend on these extras.

---

## 11. Evals

Follow Anthropic's current skill-authoring and eval practice. If the `skill-creator` skill is available in this Claude Code environment, use its workflow.

- `evals/evals.json`: at least **12 realistic prompts** with objective assertions. Cover:
  - a vague one-liner idea;
  - a detailed brief;
  - an existing codebase audit;
  - a medical-adjacent app (must trigger the "is this a medical device?" path);
  - an app for US law enforcement (CJIS, evidence integrity);
  - a B2C app with minors;
  - a fintech-ish app;
  - an HACCP app for an Italian bar;
  - an AI feature in the EU (AI Act classification);
  - a store release request;
  - a resume-from-state case;
  - a request that should NOT trigger the skill (description precision).
- Assertions check observable outputs. Examples: `.forge/compliance-matrix.md` lists GDPR with a trigger reason; the PRD has Given/When/Then criteria with IDs; formulas have sources and test vectors; DoD report generated; no gate skipped; disclaimer present; user language respected.
- Run each eval **with and without the skill** (same model, same prompt). Record pass rates, time/tokens where measurable, and qualitative notes in `evals/RESULTS.md`. This file feeds the listing's "why this beats prompting".
- Iterate on the skill text where evals fail, and record what changed.

---

## 12. Showcase example (international)

**Proposed project: "FieldSafe", a workplace safety inspection and incident reporting app** for companies operating in the EU, UK and US. Mobile offline field capture (checklists, photos with GPS/time, signatures), desktop review and analytics, PDF reports, multi-language (EN, IT, DE, ES at least), local-first with optional sync.

It exercises GDPR + UK GDPR + US state privacy, employee data and possible monitoring concerns, location data, OSHA recordkeeping vs EU Framework Directive vs UK RIDDOR, electronic signatures (eIDAS vs ESIGN/UETA), accessibility, app stores and export control (encryption).

At CP1 you may propose 2 alternatives if you find a better showcase. I approve one.

- Build it **in a separate folder outside the upload** (e.g. `../fieldsafe-showcase/`), using the pack end-to-end as a real user would, to **MVP** maturity.
- Copy into `showcase/` **only artifacts**, never source code:
  - `domain-brief.md`, PRD excerpt, `compliance-profile.json`, `compliance-matrix.md`;
  - a sample generated DPIA and privacy policy (clearly marked as samples);
  - the DoD MVP report, traceability excerpt, and a short `SHOWCASE.md` narrative.
- Take screenshots of the running app and of key artifacts for the listing, only if Agensi allows images in the upload or listing. Otherwise keep them for the listing page.
- Every friction point discovered while building FieldSafe becomes an improvement to the pack, logged in `CHANGELOG.md`.

---

## 13. Phases and checkpoints

| CP | Content | Output | Stop & report |
|---|---|---|---|
| **CP0** | Research (section 3) | `research/CP0-report.md` | ✅ |
| **CP1** | Final architecture of the pack: tree, list of skills with their exact frontmatter descriptions, domain pack list, 3 name proposals (check availability on Agensi), showcase choice, plan for CP2–CP6 with estimated effort | `research/CP1-plan.md` | ✅ |
| **CP2** | Orchestrator + 5 skills + lifecycle + DoD system + templates + domain-pack template + the 5 domain packs | Files in place; `validate_kb.py` + preflight pass | ✅ |
| **CP3a** | Laws: EU + Italy | Files + verification table | ✅ |
| **CP3b** | Laws: US federal + states | Files + verification table | ✅ |
| **CP3c** | Laws: UK, CH, CA, rest of world | Files + verification table | ✅ |
| **CP3d** | Sector packs + cross-cutting + `triggers.json` + applicability engine | Files + verification table + applicability tests | ✅ |
| **CP4** | All scripts with tests; Claude Code extras | Tests green; preflight score reported | ✅ |
| **CP5** | Evals with vs without; iterate; showcase FieldSafe to MVP | `evals/RESULTS.md`, `showcase/` | ✅ |
| **CP6** | Packaging + listing + business (section 14) + final acceptance (section 16) | Upload ZIP, listing copy, launch-deal proposal | ✅ |

Use a git repository from the start, committing at every checkpoint with clear messages. Keep `research/`, `tests/`, the showcase source and anything not meant for buyers outside the upload allowlist.

---

## 14. Listing and business deliverables (CP6)

Write `listing/` (not uploaded as part of the skill unless Agensi requires it):
- **Title** (short, searchable), **short description**, **long description**.
- **"The problem"**: niche professional software built with AI agents fails on domain understanding, compliance and release, not on code.
- **"Why this beats prompting it yourself"**: backed by `evals/RESULTS.md`, with numbers and no invented claims.
- **Example session**: a realistic, short transcript ("You say / Your agent does").
- **What's included**: skills, number of law files, jurisdictions, domain packs, templates, scripts.
- **Requirements and permissions**: Python 3 for optional scripts, web search recommended for law verification, no network calls by scripts.
- **Compatibility**: which agents, and what degrades on each.
- **Category and tags**: primary category per CP0 research (e.g. Agents & Orchestration or Frontend & Web Apps), with Legal & Compliance as secondary if allowed.
- **Disclaimer** (rule 4.7).
- **Update promise**: what buyers get in future versions, and how often. Promise only what the maintenance routine can sustain.
- **Pricing**: fixed at $17.99 one-time. Add a short comparison with similar Agensi listings and a launch-deal proposal.
- **Roadmap**: future domain packs included in updates, as a reason to buy now.

---

## 15. Writing quality bar for all skill files
- Imperative, concrete instructions. Explain *why* a rule exists so agents generalise correctly; avoid walls of capital-letter MUSTs.
- Every SKILL.md: precise trigger-oriented description, a short "when to use / when not to use", the steps, and links to references with one line on when to read each.
- Progressive disclosure: the agent should only load what the current phase needs.
- Consistent terminology across files (use the glossary in `references/lifecycle.md`).
- No placeholder text ("TODO", "lorem ipsum") in the upload. `validate_kb.py` must catch these.
- Agent-neutral wording ("the agent", "ask the user") with Claude Code tips only in clearly marked notes.

---

## 16. Final acceptance criteria (Definition of Done for this project)

- [ ] `preflight_agensi.py`: 0 failed checks. The estimated score and every remaining warning are listed with justification.
- [ ] `validate_kb.py`: 0 errors. Every law file has an official source, `last_verified` within the last 30 days at packaging time, and status and confidence. UNVERIFIED items are listed in the final report.
- [ ] All scripts tested; all tests green.
- [ ] Evals run with and without the skill; results documented; no eval assertion skipped.
- [ ] Showcase FieldSafe reached MVP DoD using the pack; artifacts in `showcase/`.
- [ ] The pack works when only the main SKILL.md is loaded, verified by a manual run in at least one non-Claude agent if available, otherwise documented as untested.
- [ ] README with installation instructions for each supported agent.
- [ ] CHANGELOG, LEGAL-UPDATES, MAINTENANCE present; version `1.0.0`.
- [ ] Upload ZIP built by `package.py` from the allowlist, with its manifest.
- [ ] Listing copy, launch-deal proposal and screenshots ready.
- [ ] Final report to me in Italian: what is inside, known limits, UNVERIFIED items, preflight score, eval results, and the exact steps for me to submit on Agensi.

**Start now with Checkpoint 0.**
