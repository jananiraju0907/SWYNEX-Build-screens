// Booking rules, carried over from Task 01
const FIELDS = ["booking_id", "service", "slot", "status", "technician"];
const NEXT = { pending: ["open", "cancelled"], open: ["closed", "cancelled"], closed: [], cancelled: [] };
const missing = b => FIELDS.filter(f => !String(b[f] || "").trim());
function actions(b) {
  if (missing(b).length) return [];
  const list = [];
  if (b.status === "pending") list.push({ to: "open", label: "Confirm booking" });
  if ((NEXT[b.status] || []).includes("cancelled")) list.push({ to: "cancelled", label: "Cancel booking" });
  return list;
}
function change(b, to) {
  const ok = !missing(b).length && (NEXT[b.status] || []).includes(to);
  return ok ? { ok, booking: { ...b, status: to } } : { ok, booking: b };
}
if (typeof module !== "undefined") module.exports = { FIELDS, missing, actions, change };
