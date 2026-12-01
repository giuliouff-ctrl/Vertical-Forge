I audited Site Check against an MVP target for Italy and Spain. The full report is `.forge/audit-report.md` in this folder. I made no changes to your source code.

**Overall:** Site Check is a working prototype, not yet an MVP. The MVP check gave 10 fail, 7 need evidence and 3 open questions, with 1 pass. There are 5 critical gaps. Three pilots already use it with real worker, injury and location data, so some gaps are live exposure.

**Fix now, before any new customer (critical):**
1. `trackInspectorLocation` sends the inspector's GPS to analytics every 5 minutes. That is employee monitoring. In Italy it falls under art. 4 of the Statuto dei lavoratori and Garante scrutiny, and in Spain it needs its own check. Capture location only at events (save, photo, sign-off), configurable and off by default.
2. Firebase Analytics runs at load with no consent, and its events carry inspector and site names. Consent is required under ePrivacy and the Italian cookie guidelines.
3. Sentry has `sendDefaultPii: true`, which sends IPs and user data to a processor that may be outside the EU.
4. Inspections, including the injury flag (health data) and photos, sit in plaintext `localStorage`. They are unencrypted and will hit the roughly 5 MB quota.
5. `buildReport` puts names and site text into HTML without escaping, which allows stored XSS.

**Also important:**
- `saveInspection` only saves inside the GPS success callback. If GPS is denied, the inspection is lost silently.
- The "signature" is a typed name on an editable HTML report, with no hash or timestamp. Reports may be used in insurance or legal disputes.
- There is no auth, roles, tenant model, sync, backup or export. Firebase is initialised but not used.
- There are no tests, although `npm test` exists. There is no lockfile, SBOM, CI or dependency audit.
- The risk-score weights are the founder's choice with no documented method. The incident rate is the US OSHA formula, with no guard for zero hours. Italy and Spain use different indices.
- The UI and reports are English only. There is no evidence of accessibility checks, and the PWA manifest and service worker are not in the repository.
- Legal documents are missing: privacy notice, DPA with customers (you are their processor), records of processing, DPIA (likely, given monitoring, location and health data), retention schedule, terms, and a worker information template.
- Functional scope is thin. There are no checklists, findings, corrective actions or incident flow, and nothing for the Italian DVR or INAIL reporting.

**Legal limits:**
- This is informational, not legal advice. The pack's law files were last verified on 2026-11-29 and I could not re-check them online.
- The pack has no Spanish law files, so every Spanish point is UNVERIFIED (low confidence). You need a Spanish source or a local lawyer.
- The EU Cyber Resilience Act likely applies to the product as sold in the EU. Its reporting duties are in force and full application is 2027-12-11. Confirm the scope.
- The applicability engine also flagged forensics and medical-device files. I think those are over-matches, but they need confirming.

**Proposed plan:** (1) this week, remove the GPS tracking, consent-gate or drop analytics, fix the Sentry setting, the XSS and the save bug, and tell the pilots. (2) Specification gate: scope, Italian and Spanish workflows, calculation method. (3) Architecture gate: encrypted storage, auth and tenants, sync, immutable reports. (4) Build with tests, i18n it/es/en, export and accessibility. (5) Compliance documents, SBOM, CI and release gate.

**Questions for you (I need your answers before the plan can start):**
1. Where is your company established, and who are the 3 pilots (sector, size, public or private)?
2. Do the pilots know about the 5-minute GPS tracking, and do they have union or labour-office agreements?
3. Do reports need legally binding signatures, or is a typed name enough?
4. Which country comes first, and which obligations must the MVP cover (DVR, INAIL, Spanish equivalents)?
5. Who chose the risk-score weights, and do customers rely on the score?
6. Is the app web-only (no app stores)?
7. Do you have a lawyer or DPO for Italian and Spanish review?

Do you approve the remediation plan, starting with the week-1 fixes? I have not started any code changes and will wait for your answer.

Files, all in `/Users/giuliobertini/Desktop/Vertical-Forge/evals/workspace/iteration-1/codebase-audit/with_skill/outputs/.forge/`:
- `audit-report.md`
- `compliance-profile.json`
- `applicability-2026-11-30.md`
- `evidence/dod-report-maturity-mvp-2026-11-30.md`
