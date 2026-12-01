# Domain brief — FieldSafe (workplace safety inspection and incident reporting)

- Version: 1.0 · Date: 2026-11-30 · Language: en
- Built from: `references/domain-packs/workplace-safety-inspection.md` (pack 1.0.0) plus the interview below.
- Showcase note: the product owner's answers were given by the pack author acting as the customer. No real customer data is used.

## 1. Profession and users
Safety officers and supervisors inspect sites (warehouses, construction sites, light manufacturing) against checklists, record hazards with photos, assign corrective actions and report incidents. HSE managers review on desktop, keep statutory injury records and report to authorities. FieldSafe targets companies with sites in the EU (Italy, Germany, Spain), the UK and the US.

## 2. Workflows in scope (MVP)
1. **Inspection**: pick site and checklist template (version pinned) → answer items offline → findings with severity and photos (time and GPS stamped at capture) → corrective actions with owner and due date → signatures (inspector and site representative) → close (record becomes immutable, hash recorded) → PDF report.
2. **Incident / near miss**: first report on site → classification → per-jurisdiction reportability check (OSHA 1904, RIDDOR, INAIL) with deadlines → statutory log entry (US) → closure.
3. **Rates**: TRC and DART incidence rates per establishment and year from case counts and hours worked.

## 3. Standards (described, never reproduced)
| Standard | Edition | Why it matters |
|---|---|---|
| ISO 45001 | 2018 + Amd 1:2024 | Customers' OHS management systems audit inspection, incident and corrective-action records |
| WCAG 2.2 | 2023 | Accessibility target for web and app |
| OWASP ASVS 5.0 / MASVS | 2025 / 2.x | Security verification levels (L2) |

## 4. Regulations (law files used)
- Workplace safety: `references/laws/sectors/work-eu-osh-framework.md`, `work-it-dlgs-81-2008.md`, `work-osha-recordkeeping.md`, `work-uk-hse-riddor.md`.
- Privacy: `references/laws/eu/gdpr.md`, `uk/uk-gdpr-dpa-duaa.md`, `us-states/state-privacy-comparison.md`, `it/codice-privacy-garante.md` (employee monitoring, Statuto dei lavoratori art. 4).
- Signatures and evidence: `references/laws/eu/eidas2.md`, `us-federal/esign-ueta.md`, `sectors/forensics-digital-evidence-principles.md`.
- Product: `references/laws/eu/cyber-resilience-act.md`, `eu/accessibility-act-en301549.md` (not an EAA service: B2B; WCAG kept as quality target), `cross-cutting/app-store-google-play.md`, `cross-cutting/export-control.md`.

## 5. Calculations
| ID | Calculation | Source |
|---|---|---|
| CALC-001 | TRC incidence rate = cases × 200,000 ÷ hours worked | BLS, "How to compute a firm's incidence rate" |
| CALC-002 | DART rate = DART cases × 200,000 ÷ hours worked | BLS (same page); OSHA |
| CALC-003 | Days away/restricted counted per case, capped at 180 | 29 CFR 1904.7(b)(3) |
| CALC-004 | Risk rating = likelihood × severity on a 5×5 matrix, configurable | Customer methodology (labelled as such; no legal formula) |

## 6. Key decisions from the interview
- GPS is captured **only at events** (photo, signature, close), never continuously: avoids employee monitoring (Italy art. 4 procedure, GDPR) — recorded as D-003.
- Signatures: simple electronic signature with an audit trail and record hash; qualified signatures out of MVP scope (D-004).
- Local-first: data stays on the device, encrypted; export/import of a full backup; optional sync deferred to production (D-005).
- Languages: EN, IT, DE, ES in the UI.

## 7. Incumbents
Generic form apps (no reportability logic, no immutable closed records) and enterprise EHS suites (expensive, online-only). FieldSafe's edge: offline evidence-grade records plus per-country reportability guidance.

## Sources
| # | Source | Type | URL | Accessed |
|---|---|---|---|---|
| 1 | eCFR, 29 CFR Part 1904 | primary | https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904 | 2026-11-30 |
| 2 | BLS, incidence rate calculation | official-report | https://www.bls.gov/iif/overview/incidence-rate-calculation.htm | 2026-11-30 |
| 3 | HSE, RIDDOR reportable incidents | primary | https://www.hse.gov.uk/riddor/reportable-incidents.htm | 2026-11-30 |
| 4 | EUR-Lex, Directive 89/391/EEC | primary | https://eur-lex.europa.eu/eli/dir/1989/391/oj | 2026-11-30 |
| 5 | Normattiva, D.Lgs. 81/2008 | primary | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81 | 2026-11-30 |
| 6 | W3C, WCAG 2.2 | standard | https://www.w3.org/TR/WCAG22/ | 2026-11-30 |
