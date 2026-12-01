import test from "node:test";
import assert from "node:assert/strict";
import { startInspection, answerItem, addSignature, closeInspection, verifyRecord, InvariantError } from "../src/domain/inspection.js";

const template = { id: "warehouse", version: 2, items: [{ id: "i1", text: "Exits clear" }, { id: "i2", text: "Racking secured" }] };
const sig = (role) => ({ role, name: role === "inspector" ? "Ann Example" : "Bo Example", image: "data:image/png;base64,AA" });

function ready() {
  const insp = startInspection({ site: "Depot 1", template, inspector: "Ann Example", now: "2026-11-30T09:00:00Z" });
  answerItem(insp, "i1", "compliant");
  answerItem(insp, "i2", "non_compliant", { likelihood: 4, severity: 4, description: "Unsecured rack", action: { owner: "Site lead", due: "2026-12-07" } });
  addSignature(insp, sig("inspector"));
  addSignature(insp, sig("site_representative"));
  return insp;
}

test("FR-001 AC-001-1 template version pinned at start", () => {
  const insp = startInspection({ site: "Depot 1", template, inspector: "Ann" });
  template.version = 3;
  assert.equal(insp.templateVersion, 2);
  template.version = 2;
});

test("FR-002 AC-002-1 non-compliant item creates a rated finding", () => {
  const insp = ready();
  const f = insp.findings[0];
  assert.equal(f.rating, 16);
  assert.equal(f.band, "high");
});

test("FR-002 AC-002-2 high finding without action blocks close", async () => {
  const insp = startInspection({ site: "Depot 1", template, inspector: "Ann" });
  answerItem(insp, "i1", "compliant");
  answerItem(insp, "i2", "non_compliant", { likelihood: 5, severity: 4 });
  addSignature(insp, sig("inspector"));
  addSignature(insp, sig("site_representative"));
  await assert.rejects(closeInspection(insp), /action_required:i2/);
});

test("FR-004 AC-004-1 close sets hash and rejects later edits (INV-01)", async () => {
  const closed = await closeInspection(ready(), "2026-11-30T10:00:00Z");
  assert.equal(closed.status, "closed");
  assert.match(closed.recordHash, /^[0-9a-f]{64}$/);
  assert.equal(await verifyRecord(closed), true);
  assert.throws(() => answerItem(closed, "i1", "not_applicable"), InvariantError);
  const tampered = { ...closed, site: "Other" };
  assert.equal(await verifyRecord(tampered), false);
});

test("close requires both signatures and all answers", async () => {
  const insp = startInspection({ site: "Depot 1", template, inspector: "Ann" });
  await assert.rejects(closeInspection(insp), /unanswered_items.*signatures_missing/);
});
