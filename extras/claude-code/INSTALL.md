# Vertical Forge — optional Claude Code extras

These files are **optional**. The pack works without them in any agent that loads Agent Skills (through Agensi or a local copy). They add four subagents and six slash commands for people who use Claude Code. They are not part of the Agensi upload (Agensi delivers skills only); distribute them separately, for example from the project's repository.

Checked against the Claude Code documentation on subagents and slash commands (code.claude.com/docs, sub-agents and slash-commands pages) on 2026-11-30. Claude Code now treats custom commands as skills, but files in `.claude/commands/` keep working.

## 1. Make the pack available locally (only if you do not use it through Agensi)

1. Copy the pack folder into your project, for example as `.vertical-forge/` (the folder that contains `README.md`, `skills/`, `references/`, `scripts/`).
2. Expose each skill to Claude Code by copying or linking its folder into `.claude/skills/`:
   `.claude/skills/forge-start/` → `.vertical-forge/skills/forge-start/` (repeat for the six skills).
3. Add one line to the project's `CLAUDE.md` so every agent knows where shared files live:
   `Vertical Forge pack root: .vertical-forge/ (paths inside the pack's SKILL.md files are relative to it).`

If you use the pack through Agensi, skip this section, but still add a pack-root line to `CLAUDE.md` if you keep a local copy of `scripts/` for the commands below.

## 2. Subagents

Copy `agents/*.md` to `.claude/agents/` (this project) or `~/.claude/agents/` (all projects).

| File | Role |
|---|---|
| `domain-researcher.md` | Researches the domain with primary sources and updates the domain brief |
| `compliance-reviewer.md` | Reviews the compliance matrix independently, from evidence on disk only |
| `qa-verifier.md` | Runs the DoD and tries to break acceptance criteria |
| `release-engineer.md` | Prepares signed releases; never handles secrets or publishes without G3 |

Restart Claude Code after adding agents, or open the agents menu to reload them.

## 3. Slash commands

Copy `commands/*.md` to `.claude/commands/`.

| Command | Does |
|---|---|
| `/forge-start` | Start or resume a project (loads the `forge-start` skill) |
| `/forge-status` | Runs `scripts/forge_status.py` and summarises |
| `/forge-gate G1` | Prepares a gate and asks the gate question |
| `/forge-dod mvp` | Runs `scripts/dod_check.py` for a level |
| `/forge-compliance` | Runs a compliance pass |
| `/forge-release android` | Prepares a release up to the G3 stop |

**Name clash:** if you installed the skills in `.claude/skills/` (section 1), `/forge-start`, `/forge-compliance` and `/forge-release` already exist as skill commands. Copy only `forge-status.md`, `forge-gate.md` and `forge-dod.md` in that case.

## 4. Hooks

No hooks are shipped. If you want a status summary at the start of each session, you can add your own hook that runs `python3 .vertical-forge/scripts/forge_status.py --project .` at session start; see the Claude Code hooks documentation. Keep hooks read-only.

## 5. Uninstall

Delete the copied files from `.claude/agents/`, `.claude/commands/` and `.claude/skills/`. The project's `.forge/` folder is unaffected.
