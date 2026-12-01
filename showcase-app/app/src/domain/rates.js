// CALC-001 TRC and CALC-002 DART incidence rates (BLS, "How to compute a firm's incidence rate").
// CALC-003 days away/restricted capped at 180 per case (29 CFR 1904.7(b)(3)(vii)).
export const BASE_HOURS = 200000;

export function incidenceRate(cases, hoursWorked) {
  if (!Number.isInteger(cases) || cases < 0) throw new RangeError("cases must be a non-negative integer");
  if (!(hoursWorked > 0)) throw new RangeError("hours worked must be greater than zero");
  return Math.round(((cases * BASE_HOURS) / hoursWorked) * 100) / 100;
}

export function cappedDays(days) {
  if (!Number.isInteger(days) || days < 0) throw new RangeError("days must be a non-negative integer");
  return Math.min(days, 180);
}

export function isRecordable(i) {
  return Boolean(i.death || i.daysAway > 0 || i.restricted || i.transfer || i.medicalTreatment ||
    i.lossOfConsciousness || i.significantDiagnosis);
}

export function isDart(i) {
  return Boolean(i.daysAway > 0 || i.restricted || i.transfer);
}

export function ratesFor(incidents, hoursWorked) {
  const recordable = incidents.filter(isRecordable);
  return {
    recordableCases: recordable.length,
    dartCases: recordable.filter(isDart).length,
    trc: incidenceRate(recordable.length, hoursWorked),
    dart: incidenceRate(recordable.filter(isDart).length, hoursWorked),
    source: "BLS incidence rate calculation; 200,000 = 100 full-time workers × 40 h × 50 weeks",
  };
}
