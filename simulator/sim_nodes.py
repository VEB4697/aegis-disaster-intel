#!/usr/bin/env python3
"""Fake sensor nodes -> backend. Stdlib only.
Use for: dev before hardware exists, load/soak tests, and the STAGE FALLBACK demo
(if venue Wi-Fi or a sensor dies, the story still plays).

  python simulator/sim_nodes.py --scenario flood_event --interval 1
  scenarios: calm | flood_event | landslide_event | heatwave | all_events
"""
import argparse, json, random, time, urllib.request
from datetime import datetime, timezone

NODES = {  # id: (module, lat, lon)  -> EDIT to your real deployment sites
    "flood-01": ("flood", 19.9975, 73.7898),
    "flood-02": ("flood", 20.0059, 73.7724),
    "slope-01": ("landslide", 19.9615, 73.6860),
    "heat-01": ("heat", 20.0110, 73.7900),
}


def payload(node, step, steps, scenario):
    module, lat, lon = NODES[node]
    p = (step / max(steps - 1, 1))  # 0..1 progress through the event
    ev = scenario in ("all_events", {"flood": "flood_event", "landslide": "landslide_event",
                                      "heat": "heatwave"}[module])
    j = lambda s: random.gauss(0, s)
    d = {"node_id": node, "module": module, "lat": lat, "lon": lon,
         "ts": datetime.now(timezone.utc).isoformat()}
    if module == "flood":
        ramp = max(0, p - 0.3) / 0.7 if ev else 0
        d["water_level_cm"] = round(max(0, 25 + 280 * ramp ** 1.5 + j(2)), 1)
        d["rain_mm_h"] = round(max(0, (45 * min(p * 2, 1) if ev else 2) + j(1)), 1)
    elif module == "landslide":
        d["soil_moisture_pct"] = round(min(100, 35 + (55 * p if ev else 3) + j(1)), 1)
        d["tilt_deg"] = round((4.0 * max(0, p - 0.4) if ev else 0) + j(0.02), 3)
        d["rain_mm_h"] = round(max(0, (35 * min(p * 2, 1) if ev else 1) + j(1)), 1)
    else:
        d["temp_c"] = round(31 + (13 * p if ev else 2) + j(0.3), 1)
        d["humidity_pct"] = round(max(10, 55 - (10 * p if ev else 0) + j(1)), 1)
    return d


def post(url, body):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=5).read()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8000/api/readings")
    ap.add_argument("--scenario", default="calm",
                    choices=["calm", "flood_event", "landslide_event", "heatwave", "all_events"])
    ap.add_argument("--steps", type=int, default=60)
    ap.add_argument("--interval", type=float, default=1.0)
    a = ap.parse_args()
    for s in range(a.steps):
        for n in NODES:
            try:
                post(a.url, payload(n, s, a.steps, a.scenario))
            except Exception as e:
                print("post failed:", e)
        print(f"step {s + 1}/{a.steps}", end="\r", flush=True)
        time.sleep(a.interval)
    print("\nscenario complete")
