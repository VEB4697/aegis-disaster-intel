# Architecture

## Data flow
`Node(s) → MQTT broker → FastAPI ingest → store → risk engine → /api/risk → dashboard + alerts`

## MQTT
- Topic: `aegis/<node_id>/telemetry` (QoS 1). Status/LWT: `aegis/<node_id>/status`.
- Payload = JSON of `backend/app/schemas.py::Reading`. `ts` in **UTC ISO-8601**. Always include `node_id`, `module`, `lat`, `lon`.
- Ingest must be idempotent (DB `UNIQUE(node_id, ts)`).

## API (v0)
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | liveness |
| POST | `/api/readings` | HTTP ingest (sim/dev/fallback) |
| GET | `/api/risk` | latest risk per node (level, score, reasons, engine) |
| GET | `/api/nodes/{id}/history` | recent readings for charts |
Planned: `/api/zones`, `/api/routes`, `/api/alerts`, `/api/report`, `/api/explain/{node}`.
OpenAPI at `/docs`: **the API contract is frozen by end of week 2**; changes need a PR approved by A3 and H.

## Risk levels
`Low <0.25 · Medium <0.5 · High <0.75 · Critical ≥0.75` (score 0..1). Alert on High/Critical with hysteresis (needs N consecutive readings; clears only after a lower level for M readings).

## Engines
- `rules-v0`: transparent baseline, fallback, benchmark (`backend/app/risk/engine.py`)
- `xgboost-v1` (A1/A2): feature-based classifier + SHAP; LSTM kept as a comparison/forecast model
- Heat index: Rothfusz regression is only valid in a limited range; clamp/flag extreme inputs rather than trusting the number.

## Hardware nodes
| Node | Sensors | Notes |
|---|---|---|
| Flood | waterproof ultrasonic (JSN-SR04T class), tipping-bucket or reed rain gauge | blind zone ~20-25 cm, median-filter readings |
| Landslide | capacitive soil moisture, MPU6050-class tilt, rain input | rigid mount; calibrate soil sensor per site; this is *indicative*, not geotechnical-grade |
| Heat | SHT31/BME280 temp+humidity (shielded) | radiation shield matters more than sensor class |
| Gateway | ESP32 + SX1276 | LoRa → MQTT bridge |
Power: solar panel + Li-ion with protection; budget in `hardware/bom/`.

## Database
See `infra/postgres/init.sql` (PostGIS geography types, GIST index on zones, idempotent readings).
