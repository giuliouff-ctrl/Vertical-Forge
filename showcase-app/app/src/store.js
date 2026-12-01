// IndexedDB store: every record is kept encrypted (crypto.js). Browser only.
import { deriveKey, encryptJSON, decryptJSON, randomBytes } from "./crypto.js";

const DB = "fieldsafe";
let db = null;
let key = null;

function request(r) {
  return new Promise((resolve, reject) => { r.onsuccess = () => resolve(r.result); r.onerror = () => reject(r.error); });
}

async function open() {
  if (db) return db;
  const r = indexedDB.open(DB, 1);
  r.onupgradeneeded = () => { r.result.createObjectStore("records"); r.result.createObjectStore("meta"); };
  db = await request(r);
  return db;
}

function tx(store, mode = "readonly") {
  return db.transaction(store, mode).objectStore(store);
}

export async function isInitialised() {
  await open();
  return Boolean(await request(tx("meta").get("salt")));
}

export async function unlock(passphrase) {
  await open();
  let salt = await request(tx("meta").get("salt"));
  if (!salt) { salt = [...randomBytes(16)]; await request(tx("meta", "readwrite").put(salt, "salt")); }
  key = await deriveKey(passphrase, new Uint8Array(salt));
  const check = await request(tx("meta").get("check"));
  if (check) await decryptJSON(key, check); // throws on a wrong passphrase
  else { const enc = await encryptJSON(key, "ok"); await request(tx("meta", "readwrite").put(enc, "check")); }
}

export async function put(record) {
  const enc = await encryptJSON(key, record);
  await request(tx("records", "readwrite").put(enc, record.id));
  return record;
}

export async function all() {
  const boxes = await request(tx("records").getAll());
  return Promise.all(boxes.map((b) => decryptJSON(key, b)));
}

export async function remove(id) {
  await request(tx("records", "readwrite").delete(id));
}
