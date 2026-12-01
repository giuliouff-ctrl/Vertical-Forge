# ADR-0001 — Stack profile: web stack (Profile W), vanilla JS PWA + Capacitor for Android

- Status: accepted (G2, 2026-11-30) · Deciders: showcase product owner, developer
- Context: offline field use on phones and tablets; build machine has 8 GB RAM and no native toolchains; MVP must ship one signed platform.
- Options (from `skills/forge-architecture/references/decision-matrix.md`): Profile N (Tauri + Expo), Profile W (PWA + Capacitor, Electron for desktop).
- Decision: **Profile W**. Vanilla JavaScript modules, no build step, zero runtime dependencies; PWA for desktop and mobile browsers; Capacitor wraps the same files for a signed Android build in CI.
- Consequences: no local native SDKs needed; Web Crypto and IndexedDB available everywhere; iOS store release deferred.
