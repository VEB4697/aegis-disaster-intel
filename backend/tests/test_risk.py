from datetime import datetime, timedelta, timezone
from fastapi.testclient import TestClient
from app.main import app
from app.risk.engine import assess, heat_index_c
from app.schemas import Reading

T0 = datetime(2026, 7, 1, tzinfo=timezone.utc)


def flood(i, level, rain=0.0):
    return Reading(node_id="f1", module="flood", ts=T0 + timedelta(minutes=5 * i),
                   lat=19.99, lon=73.79, water_level_cm=level, rain_mm_h=rain)


def test_calm_flood_is_low():
    h = [flood(i, 20) for i in range(6)]
    assert assess(h).level == "Low"


def test_fast_rise_with_rain_escalates():
    h = [flood(i, 40 + 30 * i, rain=35) for i in range(6)]
    out = assess(h)
    assert out.level in ("High", "Critical")
    assert any("Rising" in r for r in out.reasons)


def test_heat_index_monotonic():
    assert heat_index_c(42, 60) > heat_index_c(42, 20)


def test_api_roundtrip():
    c = TestClient(app)
    c.post("/api/dev/reset")
    r = c.post("/api/readings", json={"node_id": "h1", "module": "heat", "lat": 20.0, "lon": 73.8,
                                      "temp_c": 44, "humidity_pct": 55})
    assert r.status_code == 202
    risk = c.get("/api/risk").json()
    assert risk[0]["module"] == "heat" and risk[0]["level"] in ("High", "Critical")
