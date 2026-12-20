# Team assignments

Six people, six workstreams, **one buddy each** (so no single person is a point of failure). Names are placeholders: replace with real names/GitHub handles and update `.github/CODEOWNERS`.

| Role | Person | Workstream |
|---|---|---|
| **L** | Leader | Program, research, pitch, QA |
| **V** | Vaibhav | Hardware design |
| **H** | 50/50 hardware-AI member | Firmware + dashboard |
| **A1** | AI member 1 | Flood + heat ML |
| **A2** | AI member 2 | Landslide ML + geospatial |
| **A3** | AI member 3 | Backend, infra, alerts |

---
## L: Leader (program, research, pitch, quality)
**Owns:** `docs/`, `demo/`, GitHub board, rubric mapping.
1. Run the board, standups, Saturday integration day, gate reviews (G1-G4)
2. Domain research: disaster statistics, official warning gaps, interview local officials/faculty/farmers; **field visits** (site selection, validation)
3. Alert content: message templates in English/Marathi/Hindi, severity wording, what-to-do guidance
4. Pitch deck, 7-min script, written report/abstract, one-page poster
5. QA lead: write and run the acceptance checklist before each gate; own the "claims list" (every number we state must be traceable)
6. Q&A coach: build the question bank, run drills
**Buddy:** A3 (docs/tech accuracy) · **Speaks:** opening, problem/impact, close

## V: Vaibhav (hardware design and integration)
**Owns:** `hardware/` (CAD, PCB, BOM, test reports).
1. Sensor selection and BOM; supplier/lead-time tracking; spares (buy 2x critical parts)
2. KiCad PCBs: flood node, landslide node (reuse base board), gateway; power section (solar + Li-ion charging/protection, brownout-safe)
3. Fusion 360: IP-rated enclosures, sensor mounts (ultrasonic bracket, tilt-sensor rigid mount), print settings and gland strategy
4. Assembly, bring-up, calibration procedures (documented), **field mounting kit**
5. Hardware test reports: range, power draw/runtime, 48 h soak, temperature
6. Edge integration with H: pin map, power budget, sensor drivers verified on the bench
**Buddy:** H · **Speaks:** hardware design, build quality, cost per node

## H: Firmware + dashboard (hardware ↔ software bridge)
**Owns:** `firmware/`, `frontend/`, `mobile-pwa/`.
1. Weeks 1-4: ESP32 firmware (sensor read, filtering, MQTT, Wi-Fi/MQTT reconnect, deep-sleep/adaptive sampling, OTA if time), LoRa node + gateway
2. Weeks 3-8: React dashboard (map, node detail charts, alert feed, SHAP panel, demo mode) + PWA alert view
3. Config management: per-node build flags, calibration constants
**Buddy:** V (firmware/hardware), A2 (map/geo layers in UI) · **Speaks:** live system walkthrough / dashboard demo
*Note: this is the heaviest load shift in weeks 3-4. A2 builds the zones/route map layers and V helps with firmware debugging so H can start the UI on time.*

## A1: Flood and heat intelligence
**Owns:** `ml/src/flood`, `ml/src/heatwave`, `ml/src/explain`.
1. Data pipeline: historical rainfall/river/weather → features (rolling rainfall 1/3/6/24 h, rate-of-rise, forecast rainfall, antecedent wetness)
2. Models: rule baseline vs XGBoost vs LSTM (water-level forecast), time-split evaluation, lead-time metric
3. SHAP explanations exported as JSON the API/dashboard can show
4. Heat model: heat-index + temperature-trend forecast, risk classes
5. **Model cards** (data, metrics, limits) in `ml/reports/`
**Buddy:** A2 · **Speaks:** AI methodology, evaluation, explainability

## A2: Landslide intelligence and geospatial
**Owns:** `ml/src/landslide`, geo layers, routing.
1. DEM → slope/aspect/curvature; susceptibility model from public landslide inventories + rainfall thresholds
2. Short-term risk: soil moisture + rainfall intensity + tilt-rate anomaly detection (the sensor-driven part)
3. Risk-zone polygons → PostGIS `risk_zones`; Leaflet layers for the dashboard (with H)
4. Emergency routing: shelters/safe high ground from OSM; route avoiding flood zones
5. Honest-limits write-up for landslide sensing
**Buddy:** A1 · **Speaks:** landslide module, maps/routing

## A3: Backend, infra, alerts
**Owns:** `backend/`, `infra/`, `simulator/`, `.github/workflows`.
1. FastAPI service, PostGIS persistence, MQTT ingest (idempotent, UTC, bad-packet safe)
2. Model serving: load A1/A2 models, fall back to `rules-v0` on failure; every response carries `engine` + `reasons`
3. Alerts engine: thresholds + hysteresis (no alert spam), PWA push/Telegram, delivery log
4. AI situation report generator (template-based baseline; optional LLM; offline-safe)
5. Docker/Nginx/Mosquitto, CI, secrets hygiene, one-command deploy, offline demo mode
6. Simulator scenarios kept in sync with real payloads
**Buddy:** L (docs) / H (API contract) · **Speaks:** architecture, reliability, scalability

---
## Shared duties (keeps load equal)
- Everyone writes their own docs/model-card/test-report section (done = documented)
- Everyone reviews at least 2 PRs per week outside their own area
- Everyone owns **2-3 questions** in the Q&A bank and a **speaking slot** in the pitch
- Demo-day roles: Operator (drives UI), Presenter, Hardware handler (V), Network/Backup (A3), Timekeeper + Q&A router (L), Floater x1 (swap in rotation)
