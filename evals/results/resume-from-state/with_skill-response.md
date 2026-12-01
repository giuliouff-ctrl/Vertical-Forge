Welcome back. Here is where ColdChain Log stands (one screen).

**Status**
- Phase: architecture. Maturity target: MVP. Languages: English (UI: English and German). Jurisdictions: EU, DE, AT. Pack 1.0.0.
- Gates: G1 (specification) approved on 2026-11-27 with the note "CALC-002 source to confirm". G2 (architecture) and G3 (release) are pending.
- Last decision: D-009, G1 approved. Next step: architecture.

**What I did just now (read-only, nothing installed)**
- Checked the dev environment and saved it to `.forge/evidence/dev-environment-2026-11-30.md`, with a log entry D-010. Findings: Mac arm64, 8 GB RAM, only 7.9 GB of disk free; Node is present; Rust, Xcode, JDK and the Android SDK are not.
- Consequence: the heavy toolchains (Android build, signing) should run on CI. Locally you would build only the TypeScript domain core and the PWA. That points to stack profile W rather than the Tauri-based profile N.

**Open risks and assumptions**
- R-003 (high): the Bluetooth thermometer vendor API is undocumented. The plan is a spike during architecture, and it can change the stack choice.
- A-004 / CALC-002: no source yet for the mean kinetic temperature formula, and no test vectors. The domain pack gives no source for it either. I will not invent one. I need the source from you, or your OK to move the calculation out of the MVP scope.
- Gaps in the files (not blockers, but worth fixing):
  - `.forge/` has no glossary, domain brief or compliance matrix, although the architecture skill reads the matrix.
  - The compliance profile leaves 52 triggers unanswered.
  - `state.json` lists `oldest_last_verified` as 2026-11-29 and lists only 2 law files. The applicability check now flags 8 as applicable: GDPR, EU food law and HACCP, NIS2, the three app-store files and the two security files. I have not updated `state.json` with these.
  - The law files are informational only. They are not legal advice and must be confirmed with a qualified professional.

**Questions for you before I write ADR-0001 (stack profile)**
1. Is Android (Google Play) the only tablet target for the MVP, or also iPad and a desktop app?
2. Are you fine with the local/CI split above? Do you have a Google Play developer account and a CI account?
3. Which thermometer brand or model is it, and can you get its API documentation or an SDK?
4. Can you supply the CALC-002 source, or should it leave the MVP?
5. Should the sync be local-only, or do customers need data shared between devices or a server? Do sites keep records for the same period under German and Austrian rules?

Shall I continue with these steps: stack ADR proposal (scored), data model with retention, threat model (STRIDE and LINDDUN), then G2? The G2 approval stays with you.
