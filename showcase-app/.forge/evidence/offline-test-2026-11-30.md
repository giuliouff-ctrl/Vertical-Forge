# Offline test — NFR-001 (2026-11-30)

1. App loaded once from the local server; service worker active and controlling the page; cache `fieldsafe-1.0.0` held 19 entries (the full app shell).
2. Local server stopped (HTTP check returned no response).
3. Page reloaded: unlock screen rendered from cache; demo passphrase accepted; encrypted records decrypted; inspection list shown ("Depot Milano Nord · Chiusa") in Italian.
Result: pass. Browser: built-in Chromium of the Claude desktop app.
