export const LEVEL_COLOR = { Low: "#22c55e", Medium: "#eab308", High: "#f97316", Critical: "#ef4444" };
export async function getRisk() {
  const r = await fetch("/api/risk");
  if (!r.ok) throw new Error("API " + r.status);
  return r.json();
}
