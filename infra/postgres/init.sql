CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE nodes (
  node_id TEXT PRIMARY KEY,
  module  TEXT NOT NULL CHECK (module IN ('flood','landslide','heat')),
  geom    GEOGRAPHY(Point, 4326) NOT NULL,
  config  JSONB NOT NULL DEFAULT '{}',          -- thresholds, mount height, calibration
  installed_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE readings (
  id BIGSERIAL PRIMARY KEY,
  node_id TEXT REFERENCES nodes(node_id),
  ts TIMESTAMPTZ NOT NULL,                       -- always UTC
  payload JSONB NOT NULL,
  UNIQUE (node_id, ts)                           -- idempotent ingest (MQTT may redeliver)
);
CREATE INDEX ON readings (node_id, ts DESC);

CREATE TABLE risk_assessments (
  id BIGSERIAL PRIMARY KEY,
  node_id TEXT REFERENCES nodes(node_id),
  ts TIMESTAMPTZ NOT NULL,
  level TEXT NOT NULL, score REAL NOT NULL,
  engine TEXT NOT NULL, reasons JSONB NOT NULL
);

CREATE TABLE risk_zones (                        -- polygons from ML/GIS (A2)
  id SERIAL PRIMARY KEY, module TEXT NOT NULL, level TEXT NOT NULL,
  geom GEOGRAPHY(MultiPolygon, 4326) NOT NULL, source TEXT, updated_at TIMESTAMPTZ DEFAULT now()
);
CREATE INDEX ON risk_zones USING GIST (geom);

CREATE TABLE shelters (id SERIAL PRIMARY KEY, name TEXT, capacity INT, geom GEOGRAPHY(Point,4326));
CREATE TABLE alerts (
  id BIGSERIAL PRIMARY KEY, ts TIMESTAMPTZ DEFAULT now(), node_id TEXT, level TEXT,
  message TEXT, channel TEXT, delivered BOOLEAN DEFAULT false
);
