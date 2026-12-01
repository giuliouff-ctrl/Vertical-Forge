Before planning, there is one decision to make. The triage suggestion is the part that decides whether this is an ordinary app or a regulated medical device.

**Why it matters**
- The pack's emergency-medical pack covers documentation tools only. It lists "triage category assignment" as out of scope unless you take the medical device route.
- **EU/Germany:** software that informs clinical decisions for individual patients is a medical device under MDR Rule 11. That means class IIa at least, and IIb is plausible because under-triage can seriously harm a patient. It needs CE marking through a notified body, a quality management system, IEC 62304 and ISO 14971 processes, and clinical evaluation.
- **US:** a colour category from vitals is unlikely to meet all four FDA criteria for non-device clinical decision support. It would probably need an FDA pathway.
- "It only suggests" does not avoid this. Suggestions that drive clinical decisions still count as decision support.
- This is a provisional reading from one sentence. It is informational, not legal advice, and a regulatory professional should confirm it. The law files were last verified on 2026-11-28/30, and the 2026 FDA and MDR revision details come from secondary sources.

**Choose one route**
- **A. Documentation only:** the app records vitals with timestamps and produces a handover summary, with NEMSIS export for the US. The paramedic picks the category by hand and the app suggests nothing. This is usually not a device and is the fastest route.
- **B. Device route:** keep the suggestion and plan MDR and FDA compliance from day one, with regulatory support. It takes months to years and costs significantly more.
- **C. Training simulator only:** a triage trainer with no real patient data, clearly labelled as training.
- **D. Phased (my recommendation):** ship A first, keep the suggestion behind a feature flag and out of every release and store listing, and fund B later.

**Project plan (Vertical Forge lifecycle)**
1. **Discovery.** Domain brief, interview, glossary, PRD with requirement IDs, assumptions and compliance profile. Ends at **G1** (spec approval).
2. **Architecture.** Offline-first mobile stack, encryption, audit log, threat model. Ends at **G2**.
3. **Build.** Vertical slices with tests. If route B applies, the triage rule needs a cited protocol and test vectors.
4. **Compliance pass and hardening.** Matrix for GDPR Art. 9 health data, HIPAA (only if your customers are covered entities, which may require a business associate agreement), US state health-data laws, and EU health-data and accessibility rules. German state rescue-service laws are **UNVERIFIED** and not in the pack, so they need a local check.
5. **Release.** Signed iOS and Android builds, store privacy labels, SBOM. Ends at **G3**.

**What I did**
- Created the project state in `.forge/`.
- Selected the emergency-medical pack and recorded Germany and the US as jurisdictions.
- Wrote a provisional qualification memo, `.forge/docs/qualification-memo.md`, and logged the decisions in `.forge/decisions-log.md`.
- I wrote no PRD and no code, because they depend on your answer.

**Questions for you**
1. Which route: A, B, C or D?
2. Which triage protocol do you mean (START/mSTaRT, ESI, Manchester, or a service-specific one)? Which services or customers will use it: German Rettungsdienst, US EMS agencies, or both?
3. What maturity do you want first: prototype, MVP or production? I set "prototype" as a placeholder. It is not confirmed.
4. Is it patient-facing, or paramedic-facing only? Will it work offline in the vehicle, and what is the target platform?
5. Do you have access to a medical director or practising paramedic who can review the spec?

No gate has been approved. Once you answer, I continue with discovery.
