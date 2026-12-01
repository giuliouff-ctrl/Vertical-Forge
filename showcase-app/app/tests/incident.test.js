import test from "node:test";
import assert from "node:assert/strict";
import { reportability } from "../src/domain/reportability.js";
import { createIncident, maskForRole, usLogLine } from "../src/domain/incident.js";

const base = { site: "Depot 1", occurredAt: "2026-11-30T08:15:00Z" };

test("FR-006 AC-006-1 US hospitalisation: OSHA within 24 hours", () => {
  const r = reportability({ jurisdiction: "US", hospitalised: true });
  assert.deepEqual([r[0].authority, r[0].deadlineHours], ["OSHA", 24]);
  assert.equal(reportability({ jurisdiction: "US", death: true })[0].deadlineHours, 8);
});

test("FR-006 AC-006-2 UK over-seven-day: RIDDOR within 15 days", () => {
  const r = reportability({ jurisdiction: "UK", daysAway: 9 });
  assert.deepEqual([r[0].authority, r[0].deadlineDays], ["HSE (RIDDOR)", 15]);
  assert.equal(reportability({ jurisdiction: "UK", daysAway: 5 }).length, 0);
});

test("FR-006 AC-006-3 Italy over three days: INAIL within 2 days", () => {
  const r = reportability({ jurisdiction: "IT", daysAway: 4 });
  assert.deepEqual([r[0].authority, r[0].deadlineDays], ["INAIL", 2]);
});

test("FR-010 AC-010-1 privacy case never names the employee in the US log", () => {
  const inc = createIncident({ ...base, jurisdiction: "US", person: "Carl Example", privacyCase: true, medicalTreatment: true });
  assert.equal(usLogLine(inc, "2026-001").employee, "Privacy case");
  const open = createIncident({ ...base, jurisdiction: "US", person: "Dee Example", medicalTreatment: true });
  assert.equal(usLogLine(open, "2026-002").employee, "Dee Example");
});

test("CR-002 health details masked for non-manager roles", () => {
  const inc = createIncident({ ...base, jurisdiction: "IT", person: "Eve", injuryDescription: "Cut on hand", daysAway: 4 });
  assert.equal(maskForRole(inc, "inspector").injuryDescription, "restricted");
  assert.equal(maskForRole(inc, "hse_manager").injuryDescription, "Cut on hand");
});

test("createIncident validates required fields and caps days (CALC-003)", () => {
  assert.throws(() => createIncident({ site: "x" }), /required/);
  assert.equal(createIncident({ ...base, jurisdiction: "US", daysAway: 250 }).daysAway, 180);
});
