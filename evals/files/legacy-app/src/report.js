// Builds an HTML report; the inspector "signs" by typing their name.
export function buildReport(inspection) {
  const rows = inspection.workers.map((w) => `<tr><td>${w.name}</td><td>${w.role}</td><td>${w.injured ? "yes" : "no"}</td></tr>`).join("");
  return `<h1>${inspection.siteName}</h1><table>${rows}</table><p>Signed: ${inspection.inspectorName}</p>`;
}
