I started the specification, but I can't ask you for approval yet. I need five answers from you first, and parts of the legal content still need checking.

**Notice.** The legal and regulatory content is informational only. It is not legal advice, and a qualified professional in Italy, Germany and the UK should confirm it. I had no web access in this session. Everything about lift law (inspection intervals, record keeping, defect categories) comes from my own knowledge and is marked `UNVERIFIED`. The pack has no lift-specific law and no German law files, so I could not use it as a source for those points.

## What I produced (in `.forge/`)
- `domain-brief.md`: the lift profession, the three regulatory regimes, workflows, and the questions I couldn't answer.
- `prd.md` (v0.1 draft):
  - 19 functional requirements, 12 non-functional requirements and 10 compliance-driven requirements.
  - Given/When/Then criteria, 8 invariants, a first domain model, and the MVP cut line and Won't list.
- `glossary.md`, `assumptions.md` (18 items), `compliance-profile.json`, `compliance-matrix.md` (first pass), `traceability.csv` (41 rows), `docs/expert-review.md`, `decisions-log.md`, and the applicability and DoD reports.

## What the specification says
- **Product:** an offline-first tablet app. The technician runs a checklist (a versioned template) on a lift, takes photos, records defects, and sets the lift status. The building manager signs on the tablet. The report is sealed with a hash, synced to your server, and kept for 10 years with a legal hold option.
- **Configurable per customer:** checklists, the severity scale and report language are data per customer and country, not code. Defaults are a four-level severity scale, and Italian, German and English for the UI.
- **Amendments:** closed reports are never edited. Corrections are signed amendments that reference the original.
- **Out of the MVP:** invoicing, scheduling, parts and stock, rescue call-outs, telemetry, AI, authority portals, and qualified signatures.

## Findings that matter
1. **Maintenance visit or statutory inspection?** In all three countries the legal periodic inspection is done by a third party (ASL/ARPA or notified body in Italy, ZÜS in Germany, a competent person under LOLER in the UK). Your users are maintenance technicians. I specified the maintenance visit report. If you also want the statutory inspection, scope and legal weight change a lot.
2. **The 10 years.** I couldn't find where this comes from, so I don't know which records it covers or from when it runs. It also conflicts with GDPR deletion requests unless the retention schedule and legal hold are designed carefully.
3. **Signature.** I assumed a simple electronic signature is enough: drawn signature, name, role, time, device and report hash. Please confirm this with a lawyer or insurer in each country.
4. **Technician data.** Your customers' technicians are their employees. Any location or time tracking has labour-law consequences in Italy (Statuto dei lavoratori art. 4) and probably in Germany (works council). I made location off by default. In the GDPR roles I assumed the customer is controller and you are processor.
5. **Four months for six people is tight.** The scope covers three countries, offline sync, signature, PDF, retention and an office web view. The PRD names the first things to cut (admin screens, due dates, email sharing). Starting with one country's checklist content would also help.
6. **Bug in the pack's DoD script.** `scripts/dod_check.py` wrongly fails the calculation check (`DOD-DISC-QUAL-001`) because of a bug in its `sections()` function. I left it as failing and logged it as D-008. The pack itself was not changed.

## Questions for you (round 1 of 5)
1. Is the app for **maintenance visits** by your customers' technicians, for **statutory inspections** or thorough examinations, or both? Who exactly are your customers: maintenance companies, inspection bodies, or building owners?
2. **Platform and distribution.** iPad, Android tablets, or both? Do customers manage their devices centrally, or would they install from the app stores?
3. **Technician tracking.** Do you want any time or location capture (for example GPS at visit start or end, or on photos)? Or no location at all in the MVP?
4. **Retention and hosting.** Where does the 10-year requirement come from (a law, customer contracts, or insurers), and from which date does it run? Do customers need the server in a specific country, or is the EU enough?
5. **Checklists and languages.** Will customers bring their own checklists, or must you provide them per country? Which languages are needed for the screens and for the PDF reports?

## Next step
Please answer the five questions. Two things would help beyond that: one lift-industry practitioner per country to go through `.forge/docs/expert-review.md`, and web access to verify the legal facts. After that I'll update the PRD, close the open assumptions, and run the discovery check again. Then I'll ask you for approval of the specification (gate G1): "Do you approve this specification as the basis for the design?" I won't start architecture or code before that.
