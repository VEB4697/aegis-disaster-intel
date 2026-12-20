# Roadmap: zero to podium

Planned as **8 weeks**. I don't know the DIPEX date yet: set `T = competition day` and count backwards; if you have fewer weeks, compress phases 1-3 but **never cut Phase 4 (hardening) or Phase 5 (rehearsal)**.

## Phase 0: Kickoff (Days 0-3)
- [ ] Get the official DIPEX rubric, rules, team/prototype requirements, submission format, date
- [ ] Push this repo to GitHub, add all 6 members, enable branch protection on `main`
- [ ] Create GitHub Project board from `docs/02-TEAM-ASSIGNMENTS.md`
- [ ] **Order long-lead hardware** (BOM in `hardware/bom/BOM.md`): ESP32s, sensors, LoRa modules, PCB fab, cells
- [ ] Pick the 3 deployment sites for the case study (Leader + A2)
- [ ] Fix meeting rhythm: daily 10-min async standup, Saturday integration day, Sunday demo check
**Exit:** repo live, board populated, parts ordered, rubric in hand.

## Phase 1: Foundations (Weeks 1-2)
- Vaibhav: sensor selection locked, breadboard flood node, KiCad schematic v0, enclosure concept in Fusion 360
- H: firmware reads sensor → MQTT; Wi-Fi reconnect logic
- A1/A2: data collection + EDA notebooks, baseline features, first rule-vs-ML framing
- A3: API + simulator + Docker compose + CI green; PostGIS schema live
- Leader: research brief, problem stats, interview/visit plan, pitch skeleton
- H/A2: dashboard shows live risk on map
**GATE G1 (end W2):** *Simulator → API → dashboard shows colored risk markers live. One real sensor reading reaches the API.* Demo it to each other.

## Phase 2: Intelligence + first real node (Weeks 3-4)
- Flood XGBoost trained, **beats rule baseline on time-split holdout**; SHAP plots generated (A1)
- Landslide features from DEM (slope, aspect, curvature) + susceptibility map v1 (A2)
- Backend swaps in-memory store for PostGIS; model served via `/api/risk` with `engine` field (A3)
- Flood node v1 (dev board) deployed outdoors for first field test; PCB v1 designed + sent to fab (Vaibhav)
- MQTT end-to-end with real node; alert pipeline (PWA push or Telegram) fires on High (A3 + H)
- Leader: field visit #1, first data-quality notes, draft report outline
**GATE G2 (end W4):** *Real node drives live dashboard; ML model beats baseline with a written evaluation; an alert reaches a phone.*

## Phase 3: Differentiation + integration (Weeks 5-6)
- Landslide node + model online; heat module (weather API + node) online
- Emergency routing to nearest shelter (OSM data), AI situation report generator (template + optional LLM)
- Dashboard: zones layer, node detail charts, SHAP panel, alert feed, demo-mode toggle
- PCB v1 assembled and tested; enclosures printed (PETG/ASA) with gland/IP strategy; solar + battery validated
- LoRa link node→gateway tested at range (if parts allow)
**FEATURE FREEZE (end W6).** After this only bug fixes, polish, docs.
**GATE G3:** *Full demo script runs start-to-finish twice in a row without intervention.*

## Phase 4: Hardening (Week 7)
- 48-hour soak test of nodes; log uptime, dropped packets, drift (hardware/test-reports/)
- Failure drills: kill Wi-Fi, unplug a node, restart backend mid-demo, bad packets, dead battery
- PCB v2 or rework if needed; spare nodes assembled and flashed
- Security basics: no default passwords, MQTT auth on, secrets out of git, remove `/api/dev/reset`
- Offline demo mode + backup video recorded
**GATE G4:** *Failure drills pass; backup video exists; spare hardware ready.*

## Phase 5: Pitch and rehearsal (Week 8)
- Slides final, 7-min pitch locked, every member has a speaking part
- 5 full rehearsals (2 in front of outsiders: seniors, faculty); record and review one
- Q&A drills from `docs/04-PITCH-AND-DEMO.md` (rapid-fire, wrong-answer corrections)
- **T-3 days: code freeze.** T-1: pack, charge, test at venue-like conditions. T-0: arrive early, test power/network first.

## Weekly rhythm
| Day | What |
|---|---|
| Daily | 10-min async standup: done / doing / blocked |
| Saturday | Integration day: everyone merges to `develop`, run full stack, fix breakage together |
| Sunday | 15-min demo check: show the current best end-to-end flow; record the gate status |
