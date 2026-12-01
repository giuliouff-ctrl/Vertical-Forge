// Reportability guidance per jurisdiction. Decision support only: the HSE manager decides (A-005).
// US: 29 CFR 1904.39; UK: RIDDOR 2013 reg. 4; IT: D.Lgs. 81/2008 art. 18 and INAIL rules.
export function reportability(incident) {
  const out = [];
  const j = incident.jurisdiction;
  if (j === "US") {
    if (incident.death) out.push({ key: "us_fatality", authority: "OSHA", deadlineHours: 8, cite: "29 CFR 1904.39" });
    else if (incident.hospitalised || incident.amputation || incident.eyeLoss) {
      out.push({ key: "us_severe", authority: "OSHA", deadlineHours: 24, cite: "29 CFR 1904.39" });
    }
  }
  if (j === "UK") {
    if (incident.death || incident.specifiedInjury) out.push({ key: "uk_specified", authority: "HSE (RIDDOR)", deadlineDays: 10, cite: "RIDDOR 2013, reg. 4" });
    else if (incident.daysAway > 7) out.push({ key: "uk_over7", authority: "HSE (RIDDOR)", deadlineDays: 15, cite: "RIDDOR 2013, reg. 4" });
  }
  if (j === "IT") {
    if (incident.death) out.push({ key: "it_fatal", authority: "INAIL", deadlineHours: 24, cite: "D.Lgs. 81/2008, art. 18; INAIL" });
    else if (incident.daysAway > 3) out.push({ key: "it_over3", authority: "INAIL", deadlineDays: 2, cite: "D.Lgs. 81/2008, art. 18; INAIL" });
  }
  return out;
}
