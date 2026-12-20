from datetime import datetime, timezone
from typing import Literal, Optional
from pydantic import BaseModel, Field

Module = Literal["flood", "landslide", "heat"]
Level = Literal["Low", "Medium", "High", "Critical"]


class Reading(BaseModel):
    node_id: str
    module: Module
    ts: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    lat: float
    lon: float
    # flood
    water_level_cm: Optional[float] = None   # height above node baseline
    rain_mm_h: Optional[float] = None
    # landslide
    soil_moisture_pct: Optional[float] = None
    tilt_deg: Optional[float] = None
    # heat
    temp_c: Optional[float] = None
    humidity_pct: Optional[float] = None


class RiskOut(BaseModel):
    node_id: str
    module: Module
    lat: float
    lon: float
    level: Level
    score: float            # 0..1
    reasons: list[str]      # explainability: why this level
    engine: str             # "rules-v0" now, "xgboost-v1" later
    ts: datetime
