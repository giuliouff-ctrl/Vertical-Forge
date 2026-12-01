# Threat model — FieldSafe MVP

- Method: STRIDE (security) + LINDDUN (privacy) · Verification target: OWASP ASVS 5.0 Level 2 (web) and MASVS L1 (Android wrapper)
- Reviewed by: showcase QA reviewer (pack author), 2026-11-30

| ID | Threat | STRIDE/LINDDUN | Mitigation | Control | ASVS/MASVS area |
|---|---|---|---|---|---|
| T-01 | Lost or stolen device exposes records | Information disclosure | AES-GCM at rest, passphrase-derived key | CTL-ENC-01 | ASVS V14 data protection; MASVS-STORAGE |
| T-02 | Closed report altered after signature | Tampering | Record hash, frozen record, verification on view | CTL-INT-01 | ASVS V7 / integrity |
| T-03 | Malicious text in site or names injects markup into reports | Tampering / XSS | textContent only, strict CSP (`script-src 'self'`) | CTL-XSS-01 | ASVS V1 encoding |
| T-04 | Worker location tracked continuously | Linkability / Detectability (LINDDUN) | Event-only GPS | CTL-LOC-01 | MASVS-PRIVACY |
| T-05 | Inspector sees colleagues' injury details | Disclosure (LINDDUN) | Role-based masking of health fields | CTL-ACC-01 | ASVS V8 authorisation |
| T-06 | Third-party SDK leaks data | Information disclosure | Zero third-party scripts; CSP | CTL-SUP-01 | ASVS V10 supply chain |
| T-07 | Backup file read by others | Information disclosure | Backup encrypted with passphrase | CTL-ENC-01 | ASVS V14 |
| T-08 | Weak passphrase | Spoofing | Minimum length 8; guidance in user manual; PBKDF2 310k | CTL-ENC-01 | ASVS V6 |
