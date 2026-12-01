# Encryption at rest — evidence (2026-11-30)

1. Unit tests (`app/tests/privacy.test.js`): AC-008-1 encrypts a record with AES-GCM 256 (PBKDF2-SHA256 key), checks the ciphertext does not contain the plaintext, decrypts with the right key and fails with a wrong passphrase. Result: pass (see `test-report-2026-11-30.txt`).
2. Browser check (Chromium, local build, demo passphrase): after creating one inspection and one incident, the IndexedDB `records` store was read directly. Result: 2 records, each `{iv, data}` only; the serialized store (60,228 bytes) contains neither the person names nor the site names entered.
