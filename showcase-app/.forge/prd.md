# Product Requirements Document — FieldSafe

- Version: 1.0 · Date: 2026-11-30 · Status: approved at G1 on 2026-11-30 (showcase: product owner role played by the pack author)
- Owner: FieldSafe product owner · Language: en
- Domain pack: workplace-safety-inspection · Maturity target: MVP

## 1. Summary
FieldSafe lets safety officers inspect sites and report incidents offline on a phone or tablet, with photos, signatures and evidence-grade closed records, and helps HSE managers see which incidents are reportable in the US, UK and Italy, and compute OSHA incidence rates. It replaces paper and generic form apps that lose evidence value and ignore per-country rules.

## 2. Users and roles
| Role | Description | Key permissions | Devices / environment |
|---|---|---|---|
| Inspector | Safety officer or supervisor in the field | Create inspections and incidents, capture photos and signatures, close own inspections | Phone/tablet, often offline |
| HSE manager | Reviews records, statutory logs, rates | All of the above, view injury details, export | Desktop browser |
| Site representative | Countersigns inspection reports on the inspector's device | Sign only | Inspector's device |

## 3. Scope
- In scope (MVP): inspections with versioned checklists, findings, corrective actions, photos with event GPS, two signatures, immutable close with record hash, PDF report (print), incidents with reportability check (US OSHA 1904.39 and recordability, UK RIDDOR, Italy INAIL), TRC and DART rates, encrypted local storage, full encrypted backup export and import, UI in EN, IT, DE, ES.
- Won't (this time): server sync and multi-user accounts, OSHA ITA electronic submission file, qualified electronic signatures, HR integration, iOS store release.

## 4. Workflows
### WF-01 Inspection
1. Inspector picks a site and a checklist template; the template version is pinned.
2. For each item: compliant / non-compliant / not applicable; non-compliant creates a finding with severity, risk rating (likelihood × severity) and optional photos.
3. High-severity findings require a corrective action with owner and due date.
4. Inspector and site representative sign; the inspection is closed, becomes read-only, and its record hash is computed.
5. Output: printable report with findings, photos, actions, signatures and hash.
Exceptions: offline throughout; a closed inspection can only be superseded by a new inspection that references it.

### WF-02 Incident
1. Inspector records date, time, site, person (or "privacy case"), description, outcome flags (death, hospitalisation, amputation, eye loss, days away, restricted work, medical treatment beyond first aid, loss of consciousness, specified injury).
2. The app shows, per jurisdiction of the site, whether the event is likely reportable/recordable and the deadline, with a link to the law file; the HSE manager decides.
3. Output: incident record and, for US sites, a 300-log style line.

### WF-03 Rates
1. HSE manager enters hours worked per establishment and year; the app counts recordable and DART cases.
2. Output: TRC and DART incidence rates with the formula and source shown.

## 5. Domain model
### Entity: Inspection
- Identity: UUID · Attributes: site, templateId, templateVersion, inspector, startedAt, closedAt, status, findings[], signatures[], recordHash · Personal data: yes (names, signatures, event GPS) · Retention: 5 years after close (configurable)
### Entity: Incident
- Attributes: site, occurredAt, person (or privacyCase), outcome flags, daysAway, daysRestricted, jurisdiction · Personal data: yes, including health data (injury) · Retention: OSHA 5 years after year end for US sites; configurable elsewhere
### States: Inspection
draft → in_progress → closed (terminal). Close requires all items answered, every high-severity finding with an action, and two signatures.
### Invariants
- INV-01 A closed inspection cannot be modified; any change attempt is rejected.
- INV-02 A template version is immutable; editing creates a new version.
- INV-03 Every high-severity finding has a corrective action with owner and due date before close.
- INV-04 A privacy-concern incident never shows the person's name in the US log output.

## 6. Calculations
### CALC-001 — Total recordable case (TRC) incidence rate
- Formula: TRC = N × 200,000 ÷ EH, where N = recordable cases, EH = hours worked by all employees in the year.
- Valid ranges: N ≥ 0 integer; EH > 0 (EH = 0 is a validation error).
- Source: US Bureau of Labor Statistics, "How to compute a firm's incidence rate for safety management", https://www.bls.gov/iif/overview/incidence-rate-calculation.htm, accessed 2026-11-30.
- Test vectors: (N=10, EH=500,000) → 4.0; (N=0, EH=100,000) → 0.0; (N=3, EH=0) → error.

### CALC-002 — DART rate
- Formula: DART = D × 200,000 ÷ EH, D = cases with days away, restricted work or job transfer.
- Source: same BLS page, accessed 2026-11-30.
- Test vectors: (D=3, EH=150,000) → 4.0; (D=1, EH=2,000,000) → 0.1.

### CALC-003 — Days away cap
- Rule: days away or restricted are counted per case and capped at 180.
- Source: 29 CFR 1904.7(b)(3)(vii), eCFR https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904, accessed 2026-11-30.
- Test vectors: 200 → 180; 12 → 12; 0 → 0.

### CALC-004 — Risk rating
- Formula: rating = likelihood (1–5) × severity (1–5); bands: 1–4 low, 5–9 medium, 10–16 high, 20–25 critical.
- Source: customer methodology (configurable matrix); no legal formula. Labelled "customer method" in the UI.
- Test vectors: (2,2) → 4 low; (3,3) → 9 medium; (4,4) → 16 high; (5,4) → 20 critical; (0,3) → error.

## 7. Functional requirements
### FR-001 Create an inspection from a versioned checklist (Must, MVP)
- AC-001-1: Given template "Warehouse v2", When the inspector starts an inspection, Then the inspection records templateVersion 2 and later template edits do not change it.
### FR-002 Record findings with risk rating (Must, MVP)
- AC-002-1: Given an item answered non-compliant with likelihood 4 and severity 4, When saved, Then a finding with rating 16 "high" exists.
- AC-002-2: Given a high finding without a corrective action, When the inspector tries to close, Then closing is refused with the reason.
### FR-003 Capture photos with time and event GPS (Must, MVP)
- AC-003-1: Given location permission granted, When a photo is captured, Then it stores capture time, coordinates and SHA-256 of the image; no location is recorded between events.
- AC-003-2: Given location permission denied, When a photo is captured, Then it is saved without coordinates and marked "no location".
### FR-004 Sign and close an inspection (Must, MVP)
- AC-004-1: Given all items answered and two signatures, When the inspector closes, Then status is closed, recordHash is set, and any later edit is rejected.
### FR-005 Printable inspection report (Must, MVP)
- AC-005-1: Given a closed inspection, When the report is opened, Then it shows findings, actions, photos, signatures, template version and record hash, in the UI language.
### FR-006 Incident reportability guidance (Must, MVP)
- AC-006-1: Given a US site and an inpatient hospitalisation, When the incident is saved, Then the app shows "report to OSHA within 24 hours".
- AC-006-2: Given a UK site and over-seven-day incapacitation, When saved, Then the app shows "RIDDOR report within 15 days".
- AC-006-3: Given an Italian site and absence of more than three days, When saved, Then the app shows "INAIL report within 2 days of receiving the medical certificate" with the law file link.
### FR-007 Incidence rates (Must, MVP)
- AC-007-1: Given 10 recordable cases and 500,000 hours, When rates are computed, Then TRC is 4.0 and the formula and source are shown.
### FR-008 Encrypted local storage and backup (Must, MVP)
- AC-008-1: Given stored records, When the storage is read without the passphrase-derived key, Then content is unreadable.
- AC-008-2: Given an exported backup, When imported on a fresh install with the passphrase, Then all records and photos are restored.
### FR-009 Four UI languages (Must, MVP)
- AC-009-1: Given the language set to it, de or es, When any screen is shown, Then no English UI string remains.
### FR-010 Privacy case in US log (Should, MVP)
- AC-010-1: Given an incident marked privacy case, When the US log line is produced, Then the name column reads "Privacy case".

## 8. Non-functional requirements
- NFR-001 Works fully offline after first load (service worker); no network calls at runtime.
- NFR-002 WCAG 2.2 AA on core flows (inspection, incident, report).
- NFR-003 Data encrypted at rest with AES-GCM 256, key derived from a passphrase (PBKDF2-SHA256, 310,000 iterations).
- NFR-004 No third-party scripts, analytics or trackers.
- NFR-005 Domain core test coverage ≥ 80 % lines.

## 9. Compliance requirements
- CR-001 Event-only location capture; no continuous tracking (employee monitoring). Control CTL-LOC-01.
- CR-002 Health data (injury details) visible only to the HSE manager role on desktop; masked in inspector views. Control CTL-ACC-01.
- CR-003 Full export of a person's records for access requests. Control CTL-DSR-01.
- CR-004 Closed records immutable with SHA-256 record hash (evidence integrity, signatures). Control CTL-INT-01.
- CR-005 Retention period configurable per record type with deletion. Control CTL-RET-01.

## 10. Known gaps
- A-003: sufficiency of simple electronic signatures to be confirmed by a legal reviewer per country.
- RIDDOR and INAIL guidance is simplified to the most common cases; the HSE manager decides.
- Signed Android build runs in CI with the customer's own keystore (not on the build machine).
