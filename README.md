# AEGIS: AI-Powered Predictive Disaster Intelligence

Hyperlocal flood, landslide and heatwave early warning: low-cost IoT nodes + explainable ML + live risk map + location-based alerts.
Built for **DIPEX (state level)**. Goal: first place.

```
 ESP32 nodes ──(Wi-Fi/MQTT or LoRa→gateway)──► MQTT broker ──► FastAPI ──► PostgreSQL/PostGIS
 (flood / slope / heat)                                          │  ├─► Risk engine (rules-v0 → XGBoost + SHAP)
                                                                  │  └─► Alerts (PWA push / Telegram / SMS-ready)
                                                       React dashboard (Leaflet + Recharts) ◄─┘
```

## Quick start (dev, no Docker, no hardware)
```bash
cp .env.example .env
pip install -r backend/requirements.txt
make dev-backend            # terminal 1  → http://localhost:8000/docs
cd frontend && npm install && npm run dev   # terminal 2 → http://localhost:5173
make sim                    # terminal 3  → fake flood event drives the dashboard
make test                   # backend tests
```
Full stack: `make up` (PostGIS + Mosquitto + API + web on :8080).

## Read in this order
1. `docs/00-MASTER-PLAN.md`: strategy, scope tiers, how we win
2. `docs/01-ROADMAP.md`: week-by-week with gates
3. `docs/02-TEAM-ASSIGNMENTS.md`: who owns what
4. `docs/05-ARCHITECTURE.md`: data flow, topics, API, schema
5. `docs/03-TROUBLESHOOTING.md`, `docs/04-PITCH-AND-DEMO.md`, `docs/06-GIT-WORKFLOW.md`

## Repo map
| Path | Owner | What |
|---|---|---|
| `hardware/` | Vaibhav | Fusion 360 CAD, KiCad PCBs, BOM, test reports |
| `firmware/` | H | ESP32 node + LoRa gateway code |
| `ml/` | A1 (flood, heat), A2 (landslide, geo) | data, notebooks, training code, model cards |
| `backend/` | A3 | FastAPI, MQTT ingest, risk engine, alerts |
| `frontend/`, `mobile-pwa/` | H + A2 | dashboard and alert app |
| `simulator/` | A3 | fake nodes: dev tool and stage fallback |
| `infra/` | A3 | Docker, Nginx, Mosquitto, PostGIS schema |
| `demo/`, `docs/` | Leader | pitch, slides, backup video, rubric mapping |
