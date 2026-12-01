// Photo capture metadata: time, event-only GPS (CR-001) and SHA-256 of the image bytes (CTL-INT-01).
import { sha256Hex } from "./hash.js";

export async function photoRecord(bytes, { now = new Date().toISOString(), position = null } = {}) {
  return {
    capturedAt: now,
    location: position ? { lat: position.lat, lon: position.lon, accuracy: position.accuracy ?? null } : null,
    locationStatus: position ? "captured" : "no_location",
    sha256: await sha256Hex(bytes),
    size: bytes.byteLength,
  };
}
