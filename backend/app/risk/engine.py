"""Rule-based BASELINE risk engine (engine='rules-v0').

Why it exists: (1) the system works end-to-end from day 1, (2) it is the
benchmark the ML models must beat, (3) it is the safe fallback if a model
fails on stage. Every result carries human-readable `reasons`.
Thresholds are per-site placeholders — calibrate on real data.
"""
from datetime import timedelta
from ..schemas import Reading, RiskOut, Level

LEVELS: list[Level] = ["Low", "Medium", "High", "Critical"]


def _level(score: float) -> Level:
    return LEVELS[0 if score < 0.25 else 1 if score < 0.5 else 2 if score < 0.75 else 3]


def heat_index_c(t_c: float, rh: float) -> float:
    """NWS Rothfusz regression; falls back to temp below ~27C."""
    if t_c < 27:
        return t_c
    t = t_c * 9 / 5 + 32
    hi = (-42.379 + 2.04901523 * t + 10.14333127 * rh - 0.22475541 * t * rh
          - 0.00683783 * t * t - 0.05481717 * rh * rh + 0.00122874 * t * t * rh
          + 0.00085282 * t * rh * rh - 0.00000199 * t * t * rh * rh)
    return (hi - 32) * 5 / 9


def _rate_per_h(hist: list[Reading], attr: str, window_min: int = 30) -> float | None:
    pts = [(r.ts, getattr(r, attr)) for r in hist if getattr(r, attr) is not None]
    if len(pts) < 2:
        return None
    t_end = pts[-1][0]
    pts = [p for p in pts if p[0] >= t_end - timedelta(minutes=window_min)]
    if len(pts) < 2:
        return None
    dt_h = (pts[-1][0] - pts[0][0]).total_seconds() / 3600
    return (pts[-1][1] - pts[0][1]) / dt_h if dt_h > 0 else None


def assess(hist: list[Reading]) -> RiskOut:
    last = hist[-1]
    score, why = 0.0, []

    if last.module == "flood":
        if last.water_level_cm is not None:
            lvl = min(last.water_level_cm / 300.0, 1.0)  # 300 cm = danger mark (placeholder)
            score += 0.5 * lvl
            why.append(f"Water level {last.water_level_cm:.0f} cm above baseline")
        rate = _rate_per_h(hist, "water_level_cm")
        if rate is not None and rate > 0:
            score += 0.3 * min(rate / 100.0, 1.0)  # 100 cm/h = extreme rise
            why.append(f"Rising {rate:.0f} cm/h")
        if last.rain_mm_h:
            score += 0.2 * min(last.rain_mm_h / 50.0, 1.0)
            why.append(f"Rainfall {last.rain_mm_h:.0f} mm/h")

    elif last.module == "landslide":
        if last.soil_moisture_pct is not None:
            score += 0.4 * min(max(last.soil_moisture_pct - 40, 0) / 50.0, 1.0)
            why.append(f"Soil moisture {last.soil_moisture_pct:.0f}%")
        rate = _rate_per_h(hist, "tilt_deg", window_min=60)
        if rate is not None and abs(rate) > 0:
            score += 0.35 * min(abs(rate) / 2.0, 1.0)  # 2 deg/h = abnormal
            why.append(f"Tilt changing {rate:+.2f} deg/h")
        if last.rain_mm_h:
            score += 0.25 * min(last.rain_mm_h / 40.0, 1.0)
            why.append(f"Rainfall {last.rain_mm_h:.0f} mm/h")

    elif last.module == "heat" and last.temp_c is not None and last.humidity_pct is not None:
        hi = heat_index_c(last.temp_c, last.humidity_pct)
        score = min(max((hi - 30) / 25.0, 0.0), 1.0)
        why.append(f"Heat index {hi:.1f} C (temp {last.temp_c:.1f} C, RH {last.humidity_pct:.0f}%)")

    score = round(min(score, 1.0), 3)
    return RiskOut(node_id=last.node_id, module=last.module, lat=last.lat, lon=last.lon,
                   level=_level(score), score=score, reasons=why or ["No data yet"],
                   engine="rules-v0", ts=last.ts)
