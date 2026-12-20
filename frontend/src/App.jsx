// Skeleton (H owns). Next: zones layer, node detail charts (Recharts), SHAP panel,
// alert feed, shelter/route layer, demo-mode toggle, offline fallback banner.
import { MapContainer, TileLayer, CircleMarker, Popup } from "react-leaflet";
import usePolling from "./hooks/usePolling.js";
import { getRisk, LEVEL_COLOR } from "./lib/api.js";

export default function App() {
  const { data, error } = usePolling(getRisk, 3000);
  return (
    <div className="h-screen flex flex-col">
      <header className="px-4 py-3 border-b border-slate-800 flex items-center justify-between">
        <h1 className="text-lg font-semibold">AEGIS <span className="text-slate-400 font-normal">Predictive Disaster Intelligence</span></h1>
        <span className={"text-xs " + (error ? "text-red-400" : "text-green-400")}>{error ? "API offline: " + error : "live"}</span>
      </header>
      <div className="flex-1 grid grid-cols-[320px_1fr] min-h-0">
        <aside className="overflow-y-auto border-r border-slate-800 p-3 space-y-2">
          {data.map((n) => (
            <div key={n.node_id} className="rounded-lg border border-slate-800 p-3">
              <div className="flex justify-between">
                <b>{n.node_id}</b>
                <span style={{ color: LEVEL_COLOR[n.level] }}>{n.level}</span>
              </div>
              <ul className="text-xs text-slate-400 mt-1 list-disc ml-4">{n.reasons.map((r) => <li key={r}>{r}</li>)}</ul>
              <div className="text-[10px] text-slate-500 mt-1">engine: {n.engine}</div>
            </div>
          ))}
          {!data.length && <p className="text-sm text-slate-500">No nodes yet. Run <code>make sim</code>.</p>}
        </aside>
        <MapContainer center={[19.9975, 73.79]} zoom={11} className="h-full w-full">
          <TileLayer attribution="&copy; OpenStreetMap" url="https://tile.openstreetmap.org/{z}/{x}/{y}.png" />
          {data.map((n) => (
            <CircleMarker key={n.node_id} center={[n.lat, n.lon]} radius={12}
              pathOptions={{ color: LEVEL_COLOR[n.level], fillColor: LEVEL_COLOR[n.level], fillOpacity: 0.6 }}>
              <Popup>{n.node_id}: {n.level} ({n.score})</Popup>
            </CircleMarker>
          ))}
        </MapContainer>
      </div>
    </div>
  );
}
