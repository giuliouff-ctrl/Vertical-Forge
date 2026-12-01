// Site risk score shown to the client. Weights chosen by the founder.
export function riskScore(findings) {
  const weights = { critical: 10, major: 4, minor: 1 };
  const total = findings.reduce((s, f) => s + (weights[f.severity] || 0), 0);
  return Math.min(100, Math.round(total * 2.5));
}

export function incidentRate(recordableCases, hoursWorked) {
  return (recordableCases * 200000) / hoursWorked;
}
