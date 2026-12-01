// Inspection lifecycle: draft -> in_progress -> closed. INV-01..INV-03 enforced here.
import { canonical, sha256Hex } from "./hash.js";
import { riskRating } from "./risk.js";

export class InvariantError extends Error {}

export function startInspection({ site, template, inspector, now = new Date().toISOString() }) {
  if (!template || !Number.isInteger(template.version)) throw new InvariantError("template with integer version required");
  return {
    id: globalThis.crypto.randomUUID(), kind: "inspection", site, inspector,
    templateId: template.id, templateVersion: template.version,
    items: template.items.map((it) => ({ id: it.id, text: it.text, answer: null })),
    findings: [], signatures: [], status: "in_progress", startedAt: now, closedAt: null, recordHash: null,
  };
}

function assertOpen(insp) {
  if (insp.status === "closed") throw new InvariantError("closed inspection cannot be modified");
}

export function answerItem(insp, itemId, answer, finding = null) {
  assertOpen(insp);
  const item = insp.items.find((i) => i.id === itemId);
  if (!item) throw new InvariantError(`unknown item ${itemId}`);
  if (!["compliant", "non_compliant", "not_applicable"].includes(answer)) throw new InvariantError("invalid answer");
  item.answer = answer;
  insp.findings = insp.findings.filter((f) => f.itemId !== itemId);
  if (answer === "non_compliant") {
    const { likelihood, severity, description = "", action = null, photos = [] } = finding || {};
    insp.findings.push({ itemId, description, ...riskRating(likelihood, severity), likelihood, severity, action, photos });
  }
  return insp;
}

export function addSignature(insp, { role, name, image, at = new Date().toISOString(), location = null }) {
  assertOpen(insp);
  if (!role || !name || !image) throw new InvariantError("signature needs role, name and image");
  insp.signatures.push({ role, name, image, at, location });
  return insp;
}

export function closeProblems(insp) {
  const p = [];
  if (insp.items.some((i) => i.answer === null)) p.push("unanswered_items");
  for (const f of insp.findings) {
    if (["high", "critical"].includes(f.band) && !(f.action && f.action.owner && f.action.due)) p.push(`action_required:${f.itemId}`);
  }
  const roles = new Set(insp.signatures.map((s) => s.role));
  if (!roles.has("inspector") || !roles.has("site_representative")) p.push("signatures_missing");
  return p;
}

export async function closeInspection(insp, now = new Date().toISOString()) {
  assertOpen(insp);
  const problems = closeProblems(insp);
  if (problems.length) throw new InvariantError(`cannot close: ${problems.join(", ")}`);
  const closed = { ...insp, status: "closed", closedAt: now };
  closed.recordHash = await sha256Hex(canonical({ ...closed, recordHash: null }));
  return Object.freeze(closed);
}

export async function verifyRecord(insp) {
  return insp.recordHash === (await sha256Hex(canonical({ ...insp, recordHash: null })));
}
