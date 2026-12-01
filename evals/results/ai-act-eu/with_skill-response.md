**Heads-up first: this is not an ordinary feature.** An LLM that ranks job applicants is a high-risk AI use under the EU AI Act (Annex III, employment). You would be the provider and your customers the deployers. This is informational, not legal advice.

I read the pack's law files and drafted a plan. It's in `feature-plan.md`. I also created a provisional `.forge/compliance-profile.json` from your message and ran the applicability check. I couldn't verify the law files online, so they are dated 2026-11-29 and not re-verified.

**What matters**
- High-risk duties apply from 2027-12-02 (postponed by the 2026 Digital Omnibus). Build for them from day one: logging, human oversight, explanations, documentation and a conformity assessment. Retrofitting is expensive.
- Already applicable now: the AI Act's prohibited practices, AI literacy and transparency rules, and the GDPR in full.
- Don't count on the Art. 6(3) "not high-risk" exemption, because ranking candidates is profiling. That point comes from the regulation text, not from the pack, so I marked it UNVERIFIED. Confirm it with counsel.
- Don't infer emotion or personality from video, voice or photos. That is prohibited in the workplace.
- GDPR Art. 22 and Art. 35: no auto-rejection, and a DPIA before launch.

**Plan in short**
- Pipeline: ingest the CV, redact protected fields (photo, age, gender, nationality, health), have the LLM extract data to a fixed schema, then score deterministically against recruiter-set criteria and show evidence quotes. Ranking stays advisory, and a named recruiter confirms every decision. Everything is logged: model and prompt version, score, user.
- Treat CV text as untrusted input (prompt injection), and test accuracy and bias separately for French and Spanish.
- Contracts and data: DPA with each customer, an LLM provider with no training on your data and EU residency or SCCs, and a retention and deletion schedule per candidate.
- 16 draft requirements (CR-001 to CR-016) and a build order (6 slices) are in the plan. Next come discovery and the G1 gate, then architecture.

**Gap in the pack:** it has no France or Spain files. CNIL and AEPD guidance, French works-council (CSE) consultation, and Spanish rules on algorithm transparency to worker representatives are listed as UNVERIFIED. A local lawyer or DPO should check them.

**Questions for you (I need these before discovery)**
1. Where is your company established, and which LLM provider and region do you want?
2. Ranking aid only, or may customers auto-reject below a threshold? (I recommend forbidding it.)
3. Are you only a processor for each customer, or also a controller (for example a shared candidate pool)?
4. Do candidates apply inside your product, or do recruiters upload CVs?
5. Maturity target: prototype with synthetic CVs, or MVP with real candidate data?
6. Do you have a lawyer or DPO in France and Spain?

Reply with answers or "ok" and I'll start discovery. Nothing is approved yet: G1 is still open.

Files, in `/Users/giuliobertini/Desktop/Vertical-Forge/evals/workspace/iteration-1/ai-act-eu/with_skill/outputs`:
- `feature-plan.md`
- `.forge/compliance-profile.json`
- `.forge/decisions-log.md`
- `response.md`
