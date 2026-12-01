# ADR-0003 — Evidence integrity for inspection records

- Status: accepted (G2) · Controls: CTL-INT-01, CTL-SIG-01
- Decision: photos hashed (SHA-256) at capture with time and event-only GPS; closing an inspection computes a SHA-256 over the canonical JSON of the whole record (record hash) and freezes it; any change is rejected; verification recomputes the hash on every report view.
- Signatures: simple electronic signature (drawn image + typed name + time + optional location) bound to the record hash. Qualified signatures out of MVP scope (A-003).
- References: `references/laws/sectors/forensics-digital-evidence-principles.md`, `references/laws/eu/eidas2.md`, `references/laws/us-federal/esign-ueta.md`.
