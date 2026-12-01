import test from "node:test";
import assert from "node:assert/strict";
import { photoRecord } from "../src/domain/photo.js";
import { exportForPerson } from "../src/domain/export.js";
import { expired } from "../src/domain/retention.js";
import { deriveKey, encryptJSON, decryptJSON, makeBackup, readBackup, randomBytes } from "../src/crypto.js";

test("FR-003 AC-003-1 photo stores time, event location and SHA-256", async () => {
  const p = await photoRecord(new TextEncoder().encode("abc"), { now: "2026-11-30T09:00:00Z", position: { lat: 45.4, lon: 9.2 } });
  assert.equal(p.sha256, "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
  assert.equal(p.locationStatus, "captured");
});

test("FR-003 AC-003-2 photo without permission is saved with no location", async () => {
  const p = await photoRecord(new Uint8Array([1, 2]), {});
  assert.equal(p.location, null);
  assert.equal(p.locationStatus, "no_location");
});

test("CR-003 export collects every record naming the person", () => {
  const recs = [{ kind: "incident", person: "Eve" }, { kind: "inspection", inspector: "Ann", signatures: [{ name: "eve" }] }, { kind: "incident", person: "Bo" }];
  assert.equal(exportForPerson(recs, "Eve").count, 2);
});

test("CR-005 retention lists records past five years", () => {
  const recs = [{ kind: "inspection", closedAt: "2020-01-10T00:00:00Z" }, { kind: "incident", occurredAt: "2025-06-01T00:00:00Z" }];
  assert.equal(expired(recs, new Date("2026-11-30")).length, 1);
});

test("FR-008 AC-008-1 encrypted data unreadable without the key", async () => {
  const salt = randomBytes(16);
  const key = await deriveKey("correct horse battery", salt, 1000);
  const box = await encryptJSON(key, { person: "Eve", injury: "cut" });
  assert.equal(JSON.stringify(box).includes("Eve"), false);
  assert.deepEqual(await decryptJSON(key, box), { person: "Eve", injury: "cut" });
  const wrong = await deriveKey("wrong passphrase!", salt, 1000);
  await assert.rejects(decryptJSON(wrong, box));
});

test("FR-008 AC-008-2 backup restores all records with the passphrase", async () => {
  const recs = [{ id: "a", kind: "incident" }, { id: "b", kind: "inspection" }];
  const b = await makeBackup("correct horse battery", recs, 1000);
  assert.deepEqual(await readBackup("correct horse battery", JSON.parse(JSON.stringify(b))), recs);
  await assert.rejects(readBackup("not the passphrase", b));
  await assert.rejects(deriveKey("short", new Uint8Array(16)), /8 characters/);
});
