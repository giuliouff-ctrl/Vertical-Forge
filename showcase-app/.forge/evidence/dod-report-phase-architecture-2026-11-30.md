# DoD report — phase-architecture

Project: FieldSafe · Date: 2026-11-30 · Pack: 1.0.0

Summary: confirm 1 · pass 5 · question 4

| Rule | Title | Type | Result | Detail |
|---|---|---|---|---|
| DOD-ARCH-REL-001 | Specification gate G1 approved | automated | **pass** | G1 approved |
| DOD-ARCH-DOCS-001 | Stack profile ADR written | automated | **pass** | .forge/adr/ADR-0001-stack-profile.md |
| DOD-ARCH-OPS-001 | Development environment checked | evidence | **confirm** | 1 file(s), e.g. .forge/evidence/dev-environment-2026-11-30.md |
| DOD-ARCH-SEC-001 | Threat model with ASVS/MASVS levels | automated | **pass** | .forge/threat-model.md matches ASVS\|MASVS |
| DOD-ARCH-SEC-002 | Key management designed | manual | **question** | Key hierarchy, storage, rotation, device loss and recovery documented (ADR or threat model). |
| DOD-ARCH-PRIV-001 | Personal data classified and retention assigned | manual | **question** | Every entity field with personal data has a category, purpose and retention rule. |
| DOD-ARCH-PRIV-002 | Retention schedule drafted | automated | **pass** | 1 file(s) |
| DOD-ARCH-SEC-003 | Evidence integrity designed | manual | **question** | Hashing at capture, hash-chained audit log, custody records and timestamps designed. |
| DOD-ARCH-OPS-002 | Sync, backup and export decided | manual | **question** | Sync option chosen by ADR; backup, restore and full export designed. |
| DOD-ARCH-SEC-004 | Controls entered in traceability | automated | **pass** | no gaps |

## Questions for the user

- DOD-ARCH-OPS-001 — Development environment checked: please confirm the evidence: 1 file(s), e.g. .forge/evidence/dev-environment-2026-11-30.md (pass criterion: Evidence file present.)
- DOD-ARCH-SEC-002 — Key management designed: Key hierarchy, storage, rotation, device loss and recovery documented (ADR or threat model). (pass criterion: Reviewer confirms.)
- DOD-ARCH-PRIV-001 — Personal data classified and retention assigned: Every entity field with personal data has a category, purpose and retention rule. (pass criterion: Classification table complete.)
- DOD-ARCH-SEC-003 — Evidence integrity designed: Hashing at capture, hash-chained audit log, custody records and timestamps designed. (pass criterion: Design documented in an ADR.)
- DOD-ARCH-OPS-002 — Sync, backup and export decided: Sync option chosen by ADR; backup, restore and full export designed. (pass criterion: ADR present; reviewer confirms.)
