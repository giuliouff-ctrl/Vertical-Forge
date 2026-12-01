// Encryption at rest (NFR-003, CTL-ENC-01): AES-GCM 256 with a key derived from a passphrase (PBKDF2-SHA256).
const enc = new TextEncoder();
const dec = new TextDecoder();
export const ITERATIONS = 310000;

export function randomBytes(n) {
  return globalThis.crypto.getRandomValues(new Uint8Array(n));
}

export async function deriveKey(passphrase, salt, iterations = ITERATIONS) {
  if (!passphrase || passphrase.length < 8) throw new Error("passphrase must have at least 8 characters");
  const base = await globalThis.crypto.subtle.importKey("raw", enc.encode(passphrase), "PBKDF2", false, ["deriveKey"]);
  return globalThis.crypto.subtle.deriveKey({ name: "PBKDF2", salt, iterations, hash: "SHA-256" }, base,
    { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
}

export async function encryptJSON(key, value) {
  const iv = randomBytes(12);
  const data = await globalThis.crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc.encode(JSON.stringify(value)));
  return { iv: [...iv], data: [...new Uint8Array(data)] };
}

export async function decryptJSON(key, box) {
  const plain = await globalThis.crypto.subtle.decrypt({ name: "AES-GCM", iv: new Uint8Array(box.iv) }, key, new Uint8Array(box.data));
  return JSON.parse(dec.decode(plain));
}

/** Backup file (FR-008): salt + one encrypted blob holding every record. */
export async function makeBackup(passphrase, records, iterations = ITERATIONS) {
  const salt = randomBytes(16);
  const key = await deriveKey(passphrase, salt, iterations);
  return { format: "fieldsafe-backup@1", salt: [...salt], iterations, box: await encryptJSON(key, records) };
}

export async function readBackup(passphrase, backup) {
  if (backup.format !== "fieldsafe-backup@1") throw new Error("unknown backup format");
  const key = await deriveKey(passphrase, new Uint8Array(backup.salt), backup.iterations);
  return decryptJSON(key, backup.box);
}
