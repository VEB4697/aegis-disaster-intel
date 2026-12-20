from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import mqtt_client
from .risk.engine import assess
from .schemas import Reading, RiskOut
from .store import STORE


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = mqtt_client.start()
    yield
    if client:
        client.loop_stop()


app = FastAPI(title="AEGIS Disaster Intelligence API", version="0.1.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health():
    return {"status": "ok", "nodes": len(STORE.node_ids())}


@app.post("/api/readings", status_code=202)
def ingest(r: Reading):
    STORE.add(r)
    return {"accepted": True}


@app.get("/api/risk", response_model=list[RiskOut])
def risk_all():
    return [assess(STORE.history(n)) for n in STORE.node_ids() if STORE.history(n)]


@app.get("/api/nodes/{node_id}/history")
def node_history(node_id: str, limit: int = 100):
    return STORE.history(node_id)[-limit:]


@app.post("/api/dev/reset", include_in_schema=False)
def reset():  # remove before final deployment
    STORE.clear()
    return {"ok": True}
