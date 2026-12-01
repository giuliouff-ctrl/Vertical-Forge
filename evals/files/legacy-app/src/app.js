// Site Check: construction site safety inspections (offline-first PWA)
import { initializeApp } from "firebase/app";
import { getAnalytics, logEvent } from "firebase/analytics";
import * as Sentry from "@sentry/browser";

const app = initializeApp({ apiKey: "YOUR_FIREBASE_KEY", projectId: "site-check-demo" });
const analytics = getAnalytics(app);
Sentry.init({ dsn: "YOUR_SENTRY_DSN", sendDefaultPii: true });

export function saveInspection(inspection) {
  // inspection: { siteName, inspectorName, workers: [{ name, role, injured }], photos: [dataUrl], notes }
  navigator.geolocation.getCurrentPosition((pos) => {
    inspection.lat = pos.coords.latitude;
    inspection.lon = pos.coords.longitude;
    inspection.savedAt = new Date().toISOString();
    const all = JSON.parse(localStorage.getItem("inspections") || "[]");
    all.push(inspection);
    localStorage.setItem("inspections", JSON.stringify(all));
    logEvent(analytics, "inspection_saved", { inspector: inspection.inspectorName, site: inspection.siteName });
  });
}

export function trackInspectorLocation(inspectorName) {
  // Sends the inspector's position every 5 minutes during the shift
  setInterval(() => {
    navigator.geolocation.getCurrentPosition((pos) => {
      logEvent(analytics, "inspector_position", { inspectorName, lat: pos.coords.latitude, lon: pos.coords.longitude });
    });
  }, 5 * 60 * 1000);
}
