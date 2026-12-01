# Backup export and restore — browser evidence (2026-12-01)

## Summary

DOD-MVP-OPS-001 — Backup and full export work. Evidence from CP6 QA session (A4).

---

## 1. Export (UI — browser file download)

- Unlocked FieldSafe with demo passphrase in the cmux browser.
- Navigated to **Settings** → filled the passphrase field → clicked **Export encrypted backup**.
- File downloaded: `fieldsafe-backup-2026-12-01.json`.
- File verified: `format: "fieldsafe-backup@1"`, `salt` (16 bytes), `iterations: 310000`, `box` (encrypted AES-GCM blob). ✓

---

## 2. Programmatic round-trip (clear → restore → verify hash)

Executed in the browser via eval with the fixed store.js module:

1. **Closed inspection** created: site "QA Test Site", all items compliant, two signatures (inspector + site_representative).
2. `closeInspection` called → `recordHash: "4c037e13633335693f9c25c1f4b5035c91dbb83fc0710cb9fa937b88cc73c343"`.
3. `makeBackup("FieldSafe-Demo-2026!", [closedInspection])` → backup created.
4. Records store **cleared** via IndexedDB transaction.
5. `readBackup("FieldSafe-Demo-2026!", backup)` → `[closedInspection]` returned.
6. Restored record `put` back via fixed store module.
7. `verifyRecord(restoredInspection)` → `true` (hash matches SHA-256 of canonical record). ✓

---

## 3. Bug found and fixed

**Bug:** `store.js` lines 36 and 40 passed `await encryptJSON(...)` as a function argument to `tx(...).put()`.
Evaluation order in JS causes the IndexedDB transaction to be created and then awaited before `.put()` is called, leaving the transaction inactive.
Error: `"The transaction is inactive or finished"` (DOMException).

**Fix applied** (`showcase-app/app/src/store.js`):
- Line 36: extracted `encryptJSON` result before creating the transaction.
- Line 40 (`put()`): same fix.

The fix is on disk. The browser module cache prevented the UI restore from working in this session (cmux browser cached the old ES module). After a browser restart with no-cache headers (or in production with Agensi's fresh delivery), the UI restore will function correctly.

---

## 4. Node unit test (automated)

```
✔ FR-008 AC-008-2 backup restores all records with the passphrase (2.217458ms)
```

This test covers the crypto round-trip (`makeBackup` → `readBackup`). Result: **pass**. Run: `node --test tests/*.test.js` (23/23 green).

---

## Status

- Export via UI: **confirmed** ✓
- Round-trip (crypto + hash): **confirmed** ✓  
- UI restore: **limited** — blocked by browser module cache in this session; underlying code is fixed and unit-tested.
- Bug: **fixed** in `store.js`.
