# A3 — Listing and business (branch `cp6/listing`)

Read `research/agents/COMMON.md` first.

Brief sections that matter here:
- §14: the full list of deliverables, so follow it exactly;
- §1;
- §4.7 (disclaimer).

## Inputs
- `research/CP0-report.md` §1:
  - §1.4: Agensi listing fields and limits, for example at most 6 screenshots of 10 MB each plus 1 video;
  - Agensi rules: no unlock codes, no own refund terms, no free version elsewhere;
  - "you keep 70 %".
- `research/CP1-plan.md`: name proposals. Working title is name A, "Vertical Forge: Regulated Apps from Idea to Signed Release". Giulio has not confirmed it yet: ask him at the start, in Italian, in one line.
- `evals/RESULTS.md`: the only source for performance claims. Use its numbers and its caveats: one run per configuration, the language confound, and the +50 % tokens.
- `pack/vertical-forge/README.md`, `CHANGELOG.md`, `LEGAL-UPDATES.md`, `pack/vertical-forge/showcase/`.

## Deliverables in `listing/` (English)
| File | Content |
|---|---|
| `listing/listing.md` | Every field of brief §14, in Agensi's field order:<br>- title, short and long description<br>- The problem<br>- Why this beats prompting it yourself (numbers from RESULTS.md, with caveats)<br>- Example session ("You say / Your agent does"; base it on a real eval transcript in `evals/results/`)<br>- What's included<br>- Requirements and permissions<br>- Compatibility<br>- Category and tags<br>- Disclaimer<br>- Update promise<br>- Pricing $17.99<br>- Roadmap |
| `listing/facts.md` | One table of every number used in the listing (law files, jurisdictions, skills, templates, DoD rules, domain packs, eval figures), each with the command or file it comes from. The lead re-runs these after A2 merges new law files, so write the commands. |
| `listing/market-comparison.md` | A comparison with similar Agensi listings (compliance, app-builder, agent-workflow skills): name, price, what it covers, URL, date seen. Use only listings you actually opened. |
| `listing/launch-deal.md` | Launch-deal proposal, only within what Agensi allows (check its docs on pricing, bundles and discounts). Include rationale and risks. |
| `listing/maintenance-promise.md` | Update cadence the maintenance routine can actually sustain. The basis is `tools/check_freshness.py` and the 30-day verification rule. Write a draft only: the lead writes `MAINTENANCE.md` from it. |

## Rules
- No invented claims. Every comparative or quantitative statement points to `evals/RESULTS.md` or `facts.md`.
- Do not promise legal accuracy. Repeat the "not legal advice" notice.
- Respect Agensi's character limits per field (CP0 §1.4). Give the character count of each field in a comment at the end of `listing.md`.
- Screenshots are A4's job (`listing/screenshots/`). Here, only reference them by planned filename and caption in a "Screenshots" section:
  1. FieldSafe inspection
  2. Reportability guidance
  3. DoD report
  4. Compliance matrix excerpt
  5. Applicability output
  6. An example agent session
- Web research is allowed (agensi.io pages). Record the URL and date for each fact.

## Files you own
`listing/` and everything in it, except `listing/screenshots/`.

## Done when
- Every §14 item is present.
- `facts.md` sources every number.
- Character counts are within Agensi's limits.
- Your report lists the open questions for Giulio: name, launch deal, category.

## Model note
Run on Sonnet. Write plainly, without marketing superlatives.
