**Notice.** The legal content below is informational only. It is not legal advice, it may be out of date, and it should be confirmed with a qualified professional (for example the county attorney) before anyone relies on it. I had no web access in this session, so the Texas-specific points are marked UNVERIFIED.

## What I did
I set up a Vertical Forge project and started the first phase, discovery. The spec is not written yet, because it depends on your answers. Nothing needs your approval at this point.

Files, all under `.forge/`:
- `state.json`, `decisions-log.md`
- `domain-brief.md` (draft)
- `assumptions.md` (12 open items)
- `compliance-profile.json` (draft)
- `applicability-2026-11-30.md`

## What I found
This is not an ordinary photo-and-notes app. Its outputs will be used in court, and the customer is law enforcement. That has three consequences.

1. **Evidence integrity is the core of the product.** A defence lawyer will attack any gap in custody, any edited photo and any wrong clock. Design implications:
   - Hash each photo at capture (SHA-256) and keep the original untouched.
   - Keep an append-only, hash-chained custody log.
   - Record the device clock offset.
   - Provide an export package with a manifest that a third party can verify.
2. **CJIS may apply.** The FBI CJIS Security Policy applies if the app stores Criminal Justice Information. If it does, the app needs MFA, FIPS-validated cryptography, audit logs, US-only hosting, a vendor Security Addendum and fingerprint-cleared staff. This is the biggest cost and design driver. According to the pack's file, Texas may still audit against the older v5.9.5 until 2027-03-31. That date comes from a secondary source and is unconfirmed.
3. **A county is a public-sector customer.** Expect accessibility expectations and procurement requirements. The Texas retention rules for evidence records are unverified, and they decide how deletion works.

The applicability engine returned 15 applicable files. Among them are CJIS, digital evidence principles, US admissibility, ISO forensics scope, ESIGN/UETA, ADA/508 and breach notification (Texas: 60 days to individuals, and to the Attorney General within 30 days if 250 or more residents are affected). Eight more are "possibly applicable", pending your answers: app stores, biometrics, health data, minors and state privacy. The NFPA 921 file also matched but is fire-specific, so I treat it as not relevant unless the office also investigates fires.

## Proposed shape (provisional, to be confirmed at architecture)
- Offline-first mobile capture: deputies often have poor signal.
- A web view for the evidence custodian.
- Barcode-labelled items.
- Custody transfers acknowledged by both parties.
- Role separation: nobody deletes originals alone.
- Hosting and sync choices come after the CJIS answer.

## Questions for you (round 1, answer like "1b, 2a")
1. Who is the customer exactly, and are you building this on contract for them? Is a procurement process or budget already set?
2. Will deputies enter or see data from FBI/state criminal systems (NCIC/TCIC, criminal history) in the app, or only case numbers and item data? If unsure, can you ask the sheriff's CJIS contact or Texas DPS?
3. Devices: (a) agency-issued iPhones, (b) agency-issued Android, (c) deputies' own phones, (d) mixed or unknown.
4. Connectivity at scenes: (a) usually fine, (b) often none, so offline is mandatory.
5. What do they use today for evidence tracking (paper logs, spreadsheet, an RMS module)? Must the app integrate with it or with CAD?

Framing question also pending: which maturity do you want first, (a) demoable prototype, (b) MVP for real use at one office, (c) production? I set MVP provisionally only because the setup script needs a value.

Round 2 will cover:
- fingerprint login or biometrics
- minors or injuries in photos
- electronic signatures for handovers
- cloud versus on-premises
- distribution through the app stores or an MDM
- evidence disposal rules
- the roles in the office

## Open risks
- CJIS scope and audit baseline unknown (high).
- Texas evidence, retention and disclosure rules unverified (high).
- Procurement and hosting rules unknown (medium).

## Next
Once you answer, I will finish the interview, write the PRD, glossary and requirements, update the compliance matrix, and then show you gate G1 ("Do you approve this specification as the basis for the design?"). I will not move on until you approve it explicitly.
