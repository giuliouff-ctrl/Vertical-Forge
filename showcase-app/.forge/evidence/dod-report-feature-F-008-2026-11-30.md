# DoD report — feature — F-008

Project: FieldSafe · Date: 2026-11-30 · Pack: 1.0.0

Summary: confirm 5 · fail 1 · pass 2 · question 7

| Rule | Title | Type | Result | Detail |
|---|---|---|---|---|
| DOD-FEAT-FUNC-001 | Every acceptance criterion of the feature has a test | automated | **fail** | NFR-001: no tests; NFR-002: no tests; NFR-004: no tests; NFR-005: no tests |
| DOD-FEAT-FUNC-002 | Acceptance tests pass | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/test-report-2026-11-30.txt |
| DOD-FEAT-QUAL-001 | Domain rules and invariants are unit-tested | manual | **question** | New domain rules and invariants (INV-##) touched by the feature have unit tests in the domain core. |
| DOD-FEAT-QUAL-002 | Calculation test vectors are implemented | automated | **pass** | no gaps |
| DOD-FEAT-QUAL-003 | Lint and type checks pass | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/lint-2026-11-30.txt |
| DOD-FEAT-SEC-001 | New inputs are validated with a schema | manual | **question** | Every new input path (UI, IPC, import, sync) validates data against a schema and rejects invalid data. |
| DOD-FEAT-SEC-002 | No secrets and no personal data in code or logs | manual | **question** | Diff reviewed for keys, tokens, credentials, and log statements containing personal data. |
| DOD-FEAT-SEC-003 | No new critical or high dependency vulnerabilities | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/audit-2026-11-30.txt |
| DOD-FEAT-PRIV-001 | Compliance pass hook executed | manual | **question** | If the feature changed data categories, users, countries, AI, payments, integrations, signatures, location or retention, the compliance profile was updated and forge-compliance re-run. |
| DOD-FEAT-A11Y-001 | Automated accessibility check on new screens | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/a11y-2026-11-30.md |
| DOD-FEAT-A11Y-002 | Keyboard and screen reader path checked | manual | **question** | New interactions are reachable by keyboard (desktop/web) and announced correctly by a screen reader. |
| DOD-FEAT-I18N-001 | All new strings exist in every target language | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/i18n-2026-11-30.md |
| DOD-FEAT-DOCS-001 | Traceability updated | automated | **pass** | no gaps |
| DOD-FEAT-DOCS-002 | User-facing changes noted | manual | **question** | Changes that affect users are noted for the release notes and the user manual. |
| DOD-FEAT-REL-001 | Committed with IDs in the message | manual | **question** | Commit uses Conventional Commits and references the feature and requirement IDs. |

## Questions for the user

- DOD-FEAT-FUNC-002 — Acceptance tests pass: please confirm the evidence: 1 file(s), e.g. .forge/evidence/test-report-2026-11-30.txt (pass criterion: Report present and green.)
- DOD-FEAT-QUAL-001 — Domain rules and invariants are unit-tested: New domain rules and invariants (INV-##) touched by the feature have unit tests in the domain core. (pass criterion: User or reviewer confirms after looking at the test list.)
- DOD-FEAT-QUAL-003 — Lint and type checks pass: please confirm the evidence: 1 file(s), e.g. .forge/evidence/lint-2026-11-30.txt (pass criterion: Zero errors.)
- DOD-FEAT-SEC-001 — New inputs are validated with a schema: Every new input path (UI, IPC, import, sync) validates data against a schema and rejects invalid data. (pass criterion: Reviewer confirms per input path.)
- DOD-FEAT-SEC-002 — No secrets and no personal data in code or logs: Diff reviewed for keys, tokens, credentials, and log statements containing personal data. (pass criterion: None found.)
- DOD-FEAT-SEC-003 — No new critical or high dependency vulnerabilities: please confirm the evidence: 1 file(s), e.g. .forge/evidence/audit-2026-11-30.txt (pass criterion: No new critical/high findings, or documented exception.)
- DOD-FEAT-PRIV-001 — Compliance pass hook executed: If the feature changed data categories, users, countries, AI, payments, integrations, signatures, location or retention, the compliance profile was updated and forge-compliance re-run. (pass criterion: User confirms the answer (changed: yes/no) and, if yes, the matrix was updated.)
- DOD-FEAT-A11Y-001 — Automated accessibility check on new screens: please confirm the evidence: 1 file(s), e.g. .forge/evidence/a11y-2026-11-30.md (pass criterion: No serious or critical violations.)
- DOD-FEAT-A11Y-002 — Keyboard and screen reader path checked: New interactions are reachable by keyboard (desktop/web) and announced correctly by a screen reader. (pass criterion: Reviewer confirms.)
- DOD-FEAT-I18N-001 — All new strings exist in every target language: please confirm the evidence: 1 file(s), e.g. .forge/evidence/i18n-2026-11-30.md (pass criterion: No missing keys in any target language.)
- DOD-FEAT-DOCS-002 — User-facing changes noted: Changes that affect users are noted for the release notes and the user manual. (pass criterion: Notes exist (changelog entry or draft release notes).)
- DOD-FEAT-REL-001 — Committed with IDs in the message: Commit uses Conventional Commits and references the feature and requirement IDs. (pass criterion: Reviewer confirms.)
