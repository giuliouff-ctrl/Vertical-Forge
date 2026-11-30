# Vertical-Forge
A modular skill pack for planning, building, and releasing professional software, with domain discovery, definition-of-done gates, and regulation-aware workflows.

# Vertical Forge

A modular skill pack for building professional software from idea to release.

Vertical Forge guides AI coding agents through domain discovery, requirements, architecture, implementation, compliance review, verification, and release preparation. Its goal is to make project assumptions, decisions, evidence, and open questions visible throughout development.

## What’s included

- **Workflow skills** for discovery, architecture, building, compliance, and release
- **Domain packs** for areas such as workplace safety, food safety, health, finance, and investigations
- **Regulatory references** organized by jurisdiction and sector
- **Definition of Done checklists** for features, project phases, and product maturity
- **Templates** for PRDs, threat models, compliance matrices, privacy documents, and release plans
- **Scripts and evaluations** for validating project artifacts and measuring workflow outcomes
- **FieldSafe showcase** with example project artifacts

## How it works

Vertical Forge gives an AI coding agent a structured workflow and reusable project materials. The agent records project context and decisions, identifies relevant domain and regulatory questions, and checks work against explicit completion criteria.

The pack is modular: use the general workflow on its own, then add the domain references and templates relevant to a project.

## Repository layout

- `pack/vertical-forge/skills/` — workflow skills
- `pack/vertical-forge/references/` — domain and regulatory references
- `pack/vertical-forge/templates/` — reusable project templates
- `pack/vertical-forge/showcase/` — FieldSafe example artifacts
- `extras/` — optional agent-specific integrations
- `tools/` — validation, packaging, and project utility scripts
- `evals/` — evaluation prompts, grading tools, and results
- `research/` — research and development notes

## Getting started

Start with the skill pack’s installation guide and select the integration that matches your coding agent. The core pack uses the open `SKILL.md` format; optional integrations may provide additional commands or agents.

See [`extras/claude-code/INSTALL.md`](extras/claude-code/INSTALL.md) for the included Claude Code integration.

## Evaluation

The repository includes a benchmark comparing selected tasks with and without the pack. The results report both process artifacts and content assertions, along with methodology and limitations.

See [`evals/RESULTS.md`](evals/RESULTS.md) and [`evals/results/benchmark.md`](evals/results/benchmark.md).

## Important

Vertical Forge provides development workflows and reference material. It does not replace qualified legal, security, accessibility, or regulatory review. Verify applicable requirements against authoritative sources for each project and jurisdiction.

## License

See [`LICENSE`](LICENSE).
