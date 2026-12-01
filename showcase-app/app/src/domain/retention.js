// Retention (CR-005): records past their retention period are listed for deletion.
export const DEFAULT_RETENTION_YEARS = { inspection: 5, incident: 5 };

export function expired(records, today = new Date(), years = DEFAULT_RETENTION_YEARS) {
  return records.filter((r) => {
    const ref = r.closedAt || r.occurredAt;
    if (!ref || !(r.kind in years)) return false;
    const end = new Date(ref);
    end.setUTCFullYear(end.getUTCFullYear() + years[r.kind]);
    return end < today;
  });
}
