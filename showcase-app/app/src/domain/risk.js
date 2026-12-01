// CALC-004 Risk rating = likelihood × severity on a 5×5 matrix (customer methodology, configurable bands).
export const DEFAULT_BANDS = [
  { max: 4, band: "low" },
  { max: 9, band: "medium" },
  { max: 16, band: "high" },
  { max: 25, band: "critical" },
];

export function riskRating(likelihood, severity, bands = DEFAULT_BANDS) {
  for (const v of [likelihood, severity]) {
    if (!Number.isInteger(v) || v < 1 || v > 5) throw new RangeError("likelihood and severity must be integers 1-5");
  }
  const rating = likelihood * severity;
  return { rating, band: bands.find((b) => rating <= b.max).band };
}
