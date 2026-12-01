# A4 — QA, compatibility, showcase, screenshots (branch `cp6/qa`)

Read `research/agents/COMMON.md` first. Brief sections that matter here:
- §12 (showcase)
- §16 (final acceptance), especially "works when only the main SKILL.md is loaded" and "README with installation instructions for each supported agent"
- §4

## Tasks

### 1. README: install and compatibility
- Check `pack/vertical-forge/README.md` against `research/CP0-report.md` §1. Agensi delivers skills only via MCP, and the agent receives files on demand.
- For each agent in the Compatibility table, write precise installation steps: Claude Code, Cursor, Codex CLI, Gemini CLI and Copilot agent mode.
  - Point to Agensi's MCP setup docs (`/docs/mcp-setup`) and to each agent's own MCP configuration docs. Verify every URL on the official site.
  - Give the per-agent degradations: scripts need shell access; subagents and commands are Claude Code only (`extras/`, repo only).
- Do not change the other README sections. Edit only "Getting the pack through Agensi" and "Compatibility", and add an "Installation by agent" section if needed.

### 2. Non-Claude agent run (§16)
No non-Claude agent is installed on this Mac. Ask Giulio, in Italian:

> "Vuoi installare Gemini CLI (gratis, `npm i -g @google/gemini-cli`, ~100 MB) per il test non-Claude, o lo documentiamo come non testato?"

- **If he says yes**, he installs it himself. Then:
  1. Run a scripted session in a temp folder under your worktree (`.qa-tmp/`, gitignored), with `pack/vertical-forge/skills/forge-start/SKILL.md` as the only loaded file.
  2. Use a prompt like the `vague-idea` eval prompt.
  3. Record what worked and what degraded.
- **If he says no**, write "untested on non-Claude agents" in the README compatibility notes and in your report.

### 3. FieldSafe open DoD items
Serve FieldSafe:
```bash
python3 -m http.server 8765 --directory showcase-app/app
```
Drive it with the cmux browser:
```bash
cmux browser open http://localhost:8765
```
Then use `snapshot --interactive`, `click`, `fill` and `screenshot --out …`. If cmux is unavailable, ask Giulio to do the clicks.

- **DOD-MVP-OPS-001, backup restore round trip:**
  1. Export the encrypted backup.
  2. Clear the site data.
  3. Import the backup.
  4. Verify the inspection and its record hash are back.
  5. Save the evidence in `showcase-app/.forge/evidence/backup-restore-<date>.md`.
  6. Add the item to `showcase-app/.forge/dod-config.json` under `confirmed`, with what you observed.
  7. Re-run, from the repo root:
  ```bash
  python3 pack/vertical-forge/scripts/dod_check.py --project showcase-app --level mvp
  ```
- **Accessibility pass:**
  - keyboard-only navigation of the main flows;
  - labels and roles, using a snapshot of the accessibility tree;
  - contrast of any new UI.
  - Fix issues in `showcase-app/app/`, and add a test if logic changes.
- **i18n review of `de` and `es` strings:** flag unnatural wording. Fix only clear errors and list the rest for a native reviewer.
- Run the FieldSafe tests:
```bash
cd showcase-app/app && node --test tests/*.test.js
```
- Update `pack/vertical-forge/showcase/dod-mvp-report.md` and `SHOWCASE.md` with the new DoD numbers. Keep the role-played product owner disclosure (D-037).

### 4. Screenshots → `listing/screenshots/` (PNG, at most 6, at most 10 MB each, not uploaded with the pack)
1. `01-inspection.png`: FieldSafe inspection with a finding.
2. `02-reportability.png`: incident reportability guidance.
3. `03-dod-report.png`: the DoD MVP report rendered (open the markdown in the cmux browser, or a simple HTML render in `.qa-tmp/`).
4. `04-compliance-matrix.png`: compliance matrix excerpt.
5. `05-applicability.png`: terminal output of `scripts/applicability.py` on the showcase profile.
6. `06-session.png`: an agent session in cmux starting the pack.

Use the demo data only. Show no personal data and no paths containing Giulio's username: crop or use relative paths.

### 5. Pack-only check
Simulate "only the main SKILL.md is loaded":
1. Read `skills/forge-start/SKILL.md` alone.
2. List every instruction that would fail without the other files.
3. Confirm each has a graceful fallback in the text.

Put findings in your report. Edits to SKILL.md files go to "Requests to lead".

## Files you own
- `showcase-app/`
- `pack/vertical-forge/showcase/`
- `pack/vertical-forge/README.md`, only the install and compatibility sections
- `listing/screenshots/`
- `.qa-tmp/` (scratch, already gitignored)

## Done when
- README has install steps for each agent.
- The non-Claude test is done or declared untested.
- DOD-MVP-OPS-001 passes with evidence.
- The accessibility and i18n notes are written.
- The 6 screenshots are saved.
- All checks are green.
- Stop the FieldSafe server before finishing.

## Model note
Sonnet is enough. Ask Giulio before any install or any action outside the worktree.
