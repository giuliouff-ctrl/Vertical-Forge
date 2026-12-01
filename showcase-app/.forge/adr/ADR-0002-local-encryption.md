# ADR-0002 — Local-first storage with encryption at rest

- Status: accepted (G2) · Controls: CTL-ENC-01, CTL-EXP-01
- Decision: IndexedDB holding only AES-GCM-256 ciphertext; key derived from a user passphrase with PBKDF2-SHA256 (310,000 iterations); key never stored. Encrypted backup file (same scheme) for export and device change.
- Export control: standard Web Crypto through the platform, no custom cryptography: mass-market (EAR 5D992.c / License Exception ENC self-classification) — see `references/laws/cross-cutting/export-control.md`. Google Play encryption declaration answered accordingly.
- Consequences: lost passphrase = lost data (by design; stated in the user manual); no vendor access to data (vendor is not a processor in the MVP).
