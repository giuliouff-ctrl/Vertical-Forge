// Incident records, role-based masking of health data (CR-002) and the US log line (FR-010).
import { cappedDays, isRecordable } from "./rates.js";

export function createIncident(fields) {
  if (!fields.site || !fields.occurredAt || !fields.jurisdiction) throw new Error("site, occurredAt and jurisdiction are required");
  return {
    ...fields,
    id: fields.id || globalThis.crypto.randomUUID(),
    kind: "incident",
    privacyCase: Boolean(fields.privacyCase),
    daysAway: cappedDays(fields.daysAway || 0),
  };
}

const HEALTH_FIELDS = ["injuryDescription", "bodyPart", "treatment", "daysAway", "hospitalised", "amputation", "eyeLoss", "medicalTreatment"];

export function maskForRole(incident, role) {
  if (role === "hse_manager") return { ...incident };
  const masked = { ...incident };
  for (const f of HEALTH_FIELDS) if (f in masked) masked[f] = "restricted";
  return masked;
}

export function usLogLine(incident, caseNumber) {
  return {
    caseNumber,
    employee: incident.privacyCase ? "Privacy case" : incident.person || "",
    date: incident.occurredAt.slice(0, 10),
    recordable: isRecordable(incident),
    daysAway: incident.daysAway || 0,
  };
}
