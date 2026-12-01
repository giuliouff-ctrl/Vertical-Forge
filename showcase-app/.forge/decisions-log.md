# Decisions log

Append-only. One entry per decision (see skills/forge-start/references/lifecycle.md, section 6).

## 2026-11-30 13:46 — D-001 — Project initialised
- Phase: discovery
- Type: autonomous
- Decision: create .forge/ for 'FieldSafe', maturity target mvp.
- Reason: start of the Vertical Forge lifecycle.
- Reversible: yes

## 2026-11-30 10:30 — D-002 — Domain pack and maturity
- Phase: discovery · Type: autonomous
- Decision: workplace-safety-inspection domain pack; MVP target; UI en/it/de/es.
- Reason: closest pack; showcase brief. Reversible: yes

## 2026-11-30 10:40 — D-003 — Event-only location
- Phase: discovery · Type: autonomous
- Decision: GPS only at photo/signature events; no continuous tracking.
- Reason: avoids employee monitoring (GDPR, Statuto dei lavoratori art. 4). Reversible: yes

## 2026-11-30 10:45 — D-004 — Simple electronic signature with audit trail
- Phase: discovery · Type: autonomous · Reversible: yes (add qualified provider later)

## 2026-11-30 10:50 — D-005 — Local-first, no server in MVP
- Phase: discovery · Type: autonomous · Reason: vendor is not a processor; smaller attack surface. Reversible: yes (sync in production)

## 2026-11-30 11:00 — D-006 — G1 approved
- Phase: discovery · Type: gate · Decision: approved by the showcase product owner (pack author role-playing the customer).

## 2026-11-30 12:00 — D-007 — G2 approved
- Phase: architecture · Type: gate · Decision: Profile W, ADR-0001..0003, threat model reviewed.

## 2026-11-30 14:10 — D-008 — Pack friction fixes
- Type: autonomous · Decision: new trigger forensic_investigation; decision tree no longer selected by health_data alone; dod_check CALC section bug fixed (found by evals). Recorded in the pack CHANGELOG.

## 2026-11-30 15:20 — D-009 — QA review
- Phase: hardening · Type: autonomous
- Decision: QA review pass recorded: 23 tests green, coverage 100 % lines on domain core, browser walk-through of inspection, incident and Italian UI; border contrast defect found and fixed.
