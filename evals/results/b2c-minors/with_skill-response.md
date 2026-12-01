I've set up the Homework Planner project (`.forge/` folder, discovery phase) and run a first compliance pass. I'm stopping before any design or code, because the brief as written has a legal problem you need to decide on first.

**Legal notice.** What follows is informational, not legal advice. The pack's law files were last verified on 2026-11-29, and I couldn't re-check them against official sources in this session because there is no web access. Please confirm with a qualified professional in each jurisdiction before relying on it.

**The problem: kids 10-15, ads, and sign-up with the child's own email.** Together these hit the strictest child-privacy rules in both regions.

- **US, ages 10-12.** COPPA covers under-13s. It requires verifiable parental consent before you collect a child's email or any persistent identifier. Since 2026-04-22 it also needs separate parental consent to share children's data with third parties, which includes ad networks. Email-only sign-up by a 10-year-old doesn't satisfy it.
- **EU, ages 10-15.** GDPR Art. 8 requires parental consent below a national age between 13 and 16. Italy's is 14. You need a per-country age table.
- **Ads.** The safe route is contextual ads only: no ad identifiers, no profiling, and the ad SDK in child-directed mode. Several US state laws limit targeted ads to minors, and the EU DSA bans profiling-based ads to minors if you count as an online platform. App store rules also limit which ad networks you can use. This would change your revenue assumptions.
- **US teens 13-15.** State design-code laws protect minors up to 16 or 18. Court status keeps changing, and the pack rates its confidence in that file as medium. Plan on high-privacy defaults for everyone under 18.

The engine currently marks 15 law files as applicable and 61 as possibly applicable, pending your answers. The applicable ones include COPPA, GDPR, ePrivacy, the FTC Act, the state children's laws and the EU Cyber Resilience Act.

**Questions for you (round 1)**
1. Where is your company established, and which EU countries and US states do you want to launch in? Do you plan to include the UK?
2. Which maturity do you want first: prototype, MVP for real users, or production? I set MVP as a placeholder.
3. Are you willing to use contextual, non-personalised ads only? Or is personalised advertising essential to the revenue plan? (If the latter, I'd advise against serving it to under-18s.)
4. Will a parent be involved? For example, a parent email at sign-up, or a parent view of the planner. Without that, under-13 sign-up needs a different consent route.
5. Will it go through the App Store and Google Play, or as a web app? Will schools or teachers be involved? Will kids be able to share anything with each other, such as chat or shared planners?

Once you answer, I'll move to the domain research and the discovery interview (homework planning, how kids and parents actually use planners, competitors). Nothing has been approved. The three approval gates are all still pending, and I won't mark any as approved on your behalf.

**Files** (in `/Users/giuliobertini/Desktop/Vertical-Forge/evals/workspace/iteration-1/b2c-minors/with_skill/outputs/.forge/`):
- `state.json`
- `compliance-profile.json` (provisional: answers taken from the brief or inferred, the rest marked unknown)
- `applicability-2026-11-30.md`
- `first-findings.md`
- `assumptions.md`
- `decisions-log.md`
