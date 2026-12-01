import test from "node:test";
import assert from "node:assert/strict";
import { incidenceRate, cappedDays, ratesFor } from "../src/domain/rates.js";
import { riskRating } from "../src/domain/risk.js";

test("CALC-001 TRC test vectors", () => {
  assert.equal(incidenceRate(10, 500000), 4.0);
  assert.equal(incidenceRate(0, 100000), 0.0);
  assert.throws(() => incidenceRate(3, 0), RangeError);
});

test("CALC-002 DART test vectors", () => {
  assert.equal(incidenceRate(3, 150000), 4.0);
  assert.equal(incidenceRate(1, 2000000), 0.1);
});

test("CALC-003 days away capped at 180", () => {
  assert.equal(cappedDays(200), 180);
  assert.equal(cappedDays(12), 12);
  assert.equal(cappedDays(0), 0);
  assert.throws(() => cappedDays(-1), RangeError);
});

test("CALC-004 risk rating bands", () => {
  assert.deepEqual(riskRating(2, 2), { rating: 4, band: "low" });
  assert.deepEqual(riskRating(3, 3), { rating: 9, band: "medium" });
  assert.deepEqual(riskRating(4, 4), { rating: 16, band: "high" });
  assert.deepEqual(riskRating(5, 4), { rating: 20, band: "critical" });
  assert.throws(() => riskRating(0, 3), RangeError);
});

test("FR-007 AC-007-1 rates from incidents", () => {
  const incidents = [
    ...Array.from({ length: 7 }, () => ({ medicalTreatment: true })),
    ...Array.from({ length: 3 }, () => ({ daysAway: 2 })),
    { firstAidOnly: true },
  ];
  const r = ratesFor(incidents, 500000);
  assert.equal(r.recordableCases, 10);
  assert.equal(r.trc, 4.0);
  assert.equal(r.dart, 1.2);
  assert.match(r.source, /BLS/);
});
