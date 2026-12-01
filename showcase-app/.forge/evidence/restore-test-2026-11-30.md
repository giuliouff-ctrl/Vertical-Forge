# Backup export and restore — evidence (2026-11-30)

- Unit test AC-008-2 (`app/tests/privacy.test.js`): `makeBackup` → JSON round trip → `readBackup` restores all records; a wrong passphrase is rejected. Result: pass.
- Browser export/import through the Settings screen: **not exercised** in this showcase session (file download dialog). Open item before production.
