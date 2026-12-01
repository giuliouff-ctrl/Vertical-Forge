// Data subject export (CR-003): every record that names a person.
export function exportForPerson(records, name) {
  const needle = name.trim().toLowerCase();
  const hit = (v) => typeof v === "string" && v.toLowerCase() === needle;
  const matches = records.filter((r) => hit(r.person) || hit(r.inspector) || (r.signatures || []).some((s) => hit(s.name)));
  return { subject: name, exportedAt: new Date().toISOString(), count: matches.length, records: matches };
}
