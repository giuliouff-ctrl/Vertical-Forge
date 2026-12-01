// Offline cache (NFR-001). Cache-first for the app shell; bump VERSION on release.
const VERSION = "fieldsafe-1.0.0";
const SHELL = ["./", "index.html", "styles.css", "manifest.webmanifest", "icon.svg", "src/main.js", "src/i18n.js", "src/crypto.js",
  "src/store.js", "src/templates.js", "src/domain/hash.js", "src/domain/risk.js", "src/domain/rates.js", "src/domain/reportability.js",
  "src/domain/incident.js", "src/domain/inspection.js", "src/domain/photo.js", "src/domain/export.js", "src/domain/retention.js"];
self.addEventListener("install", (e) => e.waitUntil(caches.open(VERSION).then((c) => c.addAll(SHELL))));
self.addEventListener("activate", (e) => e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSION).map((k) => caches.delete(k))))));
self.addEventListener("fetch", (e) => e.respondWith(caches.match(e.request).then((r) => r || fetch(e.request))));
