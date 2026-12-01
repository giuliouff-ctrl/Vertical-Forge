// FieldSafe UI. All text goes through textContent (no innerHTML with data), so user input cannot inject markup.
import { t, setLang, getLang, LANGS } from "./i18n.js";
import * as store from "./store.js";
import { TEMPLATES } from "./templates.js";
import { startInspection, answerItem, addSignature, closeInspection, closeProblems, verifyRecord } from "./domain/inspection.js";
import { createIncident, maskForRole } from "./domain/incident.js";
import { reportability } from "./domain/reportability.js";
import { ratesFor } from "./domain/rates.js";
import { photoRecord } from "./domain/photo.js";
import { exportForPerson } from "./domain/export.js";
import { makeBackup, readBackup } from "./crypto.js";

const main = document.getElementById("main");
const nav = document.getElementById("nav");
const statusEl = document.getElementById("status");
const prefs = { role: "inspector", lang: "en" };
let records = [];

function h(tag, attrs = {}, ...children) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (v === true) el.setAttribute(k, "");
    else if (v !== false && v != null) el.setAttribute(k, v);
  }
  for (const c of children.flat()) if (c != null) el.append(c.nodeType ? c : document.createTextNode(String(c)));
  return el;
}

function field(labelKey, input) {
  const id = `f-${labelKey}-${Math.random().toString(36).slice(2, 7)}`;
  input.id = id;
  return h("div", {}, h("label", { for: id }, t(labelKey)), input);
}

function checkbox(key, checked = false) {
  return h("label", { class: "check" }, h("input", { type: "checkbox", name: key, checked }), t(key));
}

function say(msg) { statusEl.textContent = msg; setTimeout(() => { statusEl.textContent = ""; }, 4000); }

function render(view) {
  main.replaceChildren(view);
  document.documentElement.lang = getLang();
  main.focus();
}

function position() {
  return new Promise((resolve) => {
    if (!navigator.geolocation) return resolve(null);
    navigator.geolocation.getCurrentPosition(
      (p) => resolve({ lat: p.coords.latitude, lon: p.coords.longitude, accuracy: p.coords.accuracy }),
      () => resolve(null), { timeout: 8000, maximumAge: 60000 });
  });
}

async function persist(rec) { await store.put(rec); records = await store.all(); return rec; }

// ---------- navigation ----------
const VIEWS = { inspections: viewInspections, incidents: viewIncidents, rates: viewRates, settings: viewSettings };
let currentView = "inspections";
function drawNav() {
  nav.hidden = false;
  nav.replaceChildren(...Object.keys(VIEWS).map((k) =>
    h("button", { "aria-current": k === currentView ? "page" : false, onclick: () => go(k) }, t(k))));
  document.getElementById("brand").textContent = t("appName");
}
function go(view) { currentView = view; drawNav(); VIEWS[view](); }

// ---------- unlock ----------
function viewUnlock() {
  const pass = h("input", { type: "password", autocomplete: "current-password", minlength: "8", required: true });
  const err = h("p", { class: "error", role: "alert" });
  const form = h("form", { onsubmit: async (e) => {
    e.preventDefault();
    try { await store.unlock(pass.value); records = await store.all(); go("inspections"); }
    catch { err.textContent = t("wrongPass"); }
  } }, h("h1", {}, t("unlockTitle")), field("passphrase", pass), h("button", { class: "primary", type: "submit" }, t("unlock")), err,
  h("p", { class: "muted" }, t("offlineReady")), h("p", { class: "muted" }, t("demoNote")));
  render(form);
}

// ---------- inspections ----------
function viewInspections() {
  const list = records.filter((r) => r.kind === "inspection").sort((a, b) => b.startedAt.localeCompare(a.startedAt));
  const site = h("input", { required: true });
  const tpl = h("select", {}, TEMPLATES.map((x) => h("option", { value: x.id }, `${x.name[getLang()]} v${x.version}`)));
  render(h("section", {},
    h("h1", {}, t("inspections")),
    h("form", { class: "card", onsubmit: async (e) => {
      e.preventDefault();
      const template = TEMPLATES.find((x) => x.id === tpl.value);
      const insp = startInspection({ site: site.value.trim(), template: { ...template, items: template.items.map((i) => ({ id: i.id, text: i.text[getLang()] })) }, inspector: "" });
      await persist(insp); viewInspection(insp.id);
    } }, h("h2", {}, t("newInspection")), field("site", site), field("template", tpl), h("button", { class: "primary", type: "submit" }, t("start"))),
    h("ul", {}, list.map((i) => h("li", {}, h("button", { onclick: () => viewInspection(i.id) },
      `${i.site} · ${i.startedAt.slice(0, 10)} · ${t(`status_${i.status}`)}`))))));
}

function viewInspection(id) {
  const insp = records.find((r) => r.id === id);
  if (insp.status === "closed") return viewReport(id);
  const items = insp.items.map((item) => {
    const answer = h("select", {}, ["", "compliant", "non_compliant", "not_applicable"].map((v) =>
      h("option", { value: v, selected: item.answer === v }, v ? t({ compliant: "compliant", non_compliant: "nonCompliant", not_applicable: "notApplicable" }[v]) : "—")));
    const f = insp.findings.find((x) => x.itemId === item.id) || {};
    const lik = h("input", { type: "number", min: "1", max: "5", value: f.likelihood || "" });
    const sev = h("input", { type: "number", min: "1", max: "5", value: f.severity || "" });
    const desc = h("textarea", {}, f.description || "");
    const owner = h("input", { value: f.action?.owner || "" });
    const due = h("input", { type: "date", value: f.action?.due || "" });
    const photo = h("input", { type: "file", accept: "image/*", capture: "environment" });
    const save = async () => {
      try {
        const photos = [...(f.photos || [])];
        if (photo.files[0]) {
          const bytes = new Uint8Array(await photo.files[0].arrayBuffer());
          const meta = await photoRecord(bytes, { position: await position() });
          const dataUrl = await new Promise((res) => { const r = new FileReader(); r.onload = () => res(r.result); r.readAsDataURL(photo.files[0]); });
          photos.push({ ...meta, dataUrl });
        }
        answerItem(insp, item.id, answer.value, answer.value === "non_compliant" ? {
          likelihood: Number(lik.value), severity: Number(sev.value), description: desc.value,
          action: owner.value || due.value ? { owner: owner.value, due: due.value } : null, photos } : null);
        await persist(insp); say(t("save")); viewInspection(id);
      } catch (e) { say(`${t("errorPrefix")}: ${e.message}`); }
    };
    answer.setAttribute("aria-label", item.text);
    return h("fieldset", { class: "card" }, h("legend", {}, item.text), answer,
      h("div", {}, field("likelihood", lik), field("severity", sev), field("description", desc), field("actionOwner", owner),
        field("actionDue", due), field("addPhoto", photo)),
      f.band ? h("p", { class: `band-${f.band}` }, `${t("rating")}: ${f.rating} (${f.band})`) : null,
      h("button", { type: "button", onclick: save }, t("save")));
  });
  const problems = closeProblems(insp);
  render(h("section", {}, h("h1", {}, insp.site), h("p", {}, `${t("templateVersion")}: ${insp.templateVersion}`), items,
    signaturePad("signInspector", "inspector", insp), signaturePad("signSiteRep", "site_representative", insp),
    h("div", { class: "card" }, problems.length ? h("p", { class: "error" }, `${t("cannotClose")}: ${problems.join(", ")}`) : null,
      h("button", { class: "primary", disabled: problems.length > 0, onclick: async () => {
        const closed = await closeInspection(insp); await persist(closed); viewReport(id);
      } }, t("close")))));
}

function signaturePad(labelKey, role, insp) {
  const done = insp.signatures.find((s) => s.role === role);
  if (done) return h("div", { class: "card" }, h("h2", {}, t(labelKey)), h("p", {}, `${done.name} · ${done.at}`), h("img", { class: "thumb", src: done.image, alt: `${t(labelKey)}: ${done.name}` }));
  const canvas = h("canvas", { class: "sig", width: "600", height: "140", role: "img", "aria-label": t(labelKey) });
  const ctx = canvas.getContext("2d");
  let drawing = false;
  const pt = (e) => { const r = canvas.getBoundingClientRect(); return [(e.clientX - r.left) * canvas.width / r.width, (e.clientY - r.top) * canvas.height / r.height]; };
  canvas.addEventListener("pointerdown", (e) => { drawing = true; ctx.beginPath(); ctx.moveTo(...pt(e)); });
  canvas.addEventListener("pointermove", (e) => { if (drawing) { ctx.lineTo(...pt(e)); ctx.stroke(); } });
  canvas.addEventListener("pointerup", () => { drawing = false; });
  const name = h("input", { autocomplete: "name" });
  return h("div", { class: "card" }, h("h2", {}, t(labelKey)), canvas, field("signerName", name),
    h("div", { class: "row" }, h("button", { type: "button", onclick: () => ctx.clearRect(0, 0, canvas.width, canvas.height) }, t("clear")),
      h("button", { type: "button", onclick: async () => {
        try {
          addSignature(insp, { role, name: name.value.trim(), image: canvas.toDataURL("image/png"), location: await position() });
          if (role === "inspector") insp.inspector = name.value.trim();
          await persist(insp); viewInspection(insp.id);
        } catch (e) { say(`${t("errorPrefix")}: ${e.message}`); }
      } }, t("sign"))));
}

async function viewReport(id) {
  const insp = records.find((r) => r.id === id);
  const ok = await verifyRecord(insp);
  render(h("article", {}, h("h1", {}, `${t("report")} — ${insp.site}`),
    h("p", {}, `${t("templateVersion")}: ${insp.templateVersion} · ${insp.startedAt} → ${insp.closedAt} · ${t("status_closed")}`),
    h("ul", {}, insp.items.map((i) => h("li", {}, `${i.text}: ${t({ compliant: "compliant", non_compliant: "nonCompliant", not_applicable: "notApplicable" }[i.answer])}`))),
    insp.findings.map((f) => h("section", { class: "card" }, h("h2", {}, `${t("finding")} — ${insp.items.find((i) => i.id === f.itemId).text}`),
      h("p", { class: `band-${f.band}` }, `${t("rating")}: ${f.rating} (${f.band})`), h("p", {}, f.description),
      f.action ? h("p", {}, `${t("actionOwner")}: ${f.action.owner} · ${t("actionDue")}: ${f.action.due}`) : null,
      f.photos.map((p) => h("figure", {}, h("img", { class: "thumb", src: p.dataUrl, alt: f.description || t("finding") }),
        h("figcaption", {}, `${p.capturedAt} · ${p.location ? `${p.location.lat.toFixed(5)}, ${p.location.lon.toFixed(5)}` : t("noLocation")} · SHA-256 ${p.sha256.slice(0, 16)}…`))))),
    insp.signatures.map((s) => h("p", {}, `${s.role === "inspector" ? t("signInspector") : t("signSiteRep")}: ${s.name} · ${s.at}`)),
    h("p", {}, `${t("recordHash")}: `, h("code", {}, insp.recordHash), ok ? " ✓" : " ✗"),
    h("button", { class: "no-print primary", onclick: () => window.print() }, t("print"))));
}

// ---------- incidents ----------
function viewIncidents() {
  const list = records.filter((r) => r.kind === "incident").map((r) => maskForRole(r, prefs.role));
  const site = h("input", { required: true });
  const when = h("input", { type: "datetime-local", required: true });
  const juris = h("select", {}, ["US", "UK", "IT", "DE", "ES"].map((j) => h("option", { value: j }, j)));
  const person = h("input", {});
  const injury = h("textarea", {});
  const days = h("input", { type: "number", min: "0", value: "0" });
  const flags = ["privacyCase", "death", "hospitalised", "amputation", "eyeLoss", "specifiedInjury", "medicalTreatment", "restricted"].map((k) => checkbox(k));
  const out = h("div", { role: "status" });
  const form = h("form", { class: "card", onsubmit: async (e) => {
    e.preventDefault();
    const fl = Object.fromEntries(flags.map((l) => { const i = l.querySelector("input"); return [i.name, i.checked]; }));
    try {
      const inc = createIncident({ site: site.value, occurredAt: new Date(when.value).toISOString(), jurisdiction: juris.value,
        person: person.value, injuryDescription: injury.value, daysAway: Number(days.value), ...fl });
      await persist(inc);
      const r = reportability(inc);
      out.replaceChildren(h("h2", {}, t("reportGuidance")), r.length ? h("ul", {}, r.map((x) => h("li", {},
        `${x.authority}: ${t("within")} ${x.deadlineHours ?? x.deadlineDays} ${x.deadlineHours ? t("hours") : t("days")} (${x.cite})`))) : h("p", {}, t("noReport")));
    } catch (err) { say(`${t("errorPrefix")}: ${err.message}`); }
  } }, h("h2", {}, t("newIncident")), field("site", site), field("occurredAt", when), field("jurisdiction", juris), field("person", person),
    field("injuryDescription", injury), field("daysAway", days), flags, h("button", { class: "primary", type: "submit" }, t("save")), out);
  render(h("section", {}, h("h1", {}, t("incidents")), form,
    h("ul", {}, list.map((i) => h("li", {}, `${i.occurredAt.slice(0, 10)} · ${i.site} · ${i.jurisdiction} · ${i.privacyCase ? t("privacyCase") : i.person || ""} · ${i.injuryDescription === "restricted" ? t("restricted_value") : i.injuryDescription || ""}`)))));
}

// ---------- rates ----------
function viewRates() {
  const hours = h("input", { type: "number", min: "1", required: true });
  const out = h("div", { role: "status" });
  render(h("section", {}, h("h1", {}, t("rates")), h("form", { class: "card", onsubmit: (e) => {
    e.preventDefault();
    try {
      const r = ratesFor(records.filter((x) => x.kind === "incident"), Number(hours.value));
      out.replaceChildren(h("p", {}, `${t("trc")}: ${r.trc} · ${t("dart")}: ${r.dart}`), h("p", { class: "muted" }, t("formula")));
    } catch (err) { say(`${t("errorPrefix")}: ${err.message}`); }
  } }, field("hoursWorked", hours), h("button", { class: "primary", type: "submit" }, t("compute")), out)));
}

// ---------- settings ----------
function download(name, data) {
  const a = h("a", { href: URL.createObjectURL(new Blob([JSON.stringify(data)], { type: "application/json" })), download: name });
  a.click(); URL.revokeObjectURL(a.href);
}

function viewSettings() {
  const lang = h("select", { onchange: () => { prefs.lang = lang.value; setLang(lang.value); saveLocalPrefs(); go("settings"); } },
    LANGS.map((l) => h("option", { value: l, selected: l === getLang() }, l.toUpperCase())));
  const role = h("select", { onchange: () => { prefs.role = role.value; saveLocalPrefs(); } },
    h("option", { value: "inspector", selected: prefs.role === "inspector" }, t("roleInspector")),
    h("option", { value: "hse_manager", selected: prefs.role === "hse_manager" }, t("roleManager")));
  const bpass = h("input", { type: "password", minlength: "8" });
  const file = h("input", { type: "file", accept: "application/json" });
  const who = h("input", {});
  render(h("section", {}, h("h1", {}, t("settings")), h("div", { class: "card" }, field("language", lang), field("role", role)),
    h("div", { class: "card" }, field("passphrase", bpass), h("div", { class: "row" },
      h("button", { onclick: async () => { download(`fieldsafe-backup-${new Date().toISOString().slice(0, 10)}.json`, await makeBackup(bpass.value, records)); say(t("exportDone")); } }, t("backup"))),
      field("restore", file), h("button", { onclick: async () => {
        try { const recs = await readBackup(bpass.value, JSON.parse(await file.files[0].text())); for (const r of recs) await store.put(r); records = await store.all(); say(t("restoreDone")); }
        catch (e) { say(`${t("errorPrefix")}: ${e.message}`); }
      } }, t("restore"))),
    h("div", { class: "card" }, field("personName", who), h("button", { onclick: () => { download("person-export.json", exportForPerson(records, who.value)); say(t("exportDone")); } }, t("personExport")))));
}

function saveLocalPrefs() { try { localStorage.setItem("fieldsafe-prefs", JSON.stringify(prefs)); } catch { /* private mode */ } }
try { Object.assign(prefs, JSON.parse(localStorage.getItem("fieldsafe-prefs") || "{}")); } catch { /* ignore */ }
setLang(prefs.lang);
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
viewUnlock();
