from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import uuid

from .schemas import (
    FarmRegistration, SensorUpdate, AdvisoryResponse,
    DiagnosticResponse, IotUpdate, IotCommand
)
from .orchestrator.orchestrator import run_am_pipeline, run_pm_pipeline
from .routers import demo

app = FastAPI(title="Meri Fasal Unified AIoT Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(demo.router)

# In-memory database for demo
db = {
    "farms": {},
    "sensors": {},
    "advisories": {},
    "diagnostics": {},
    "iot_state": {
        "moisture": 0.0,
        "pump_status": "OFF",
        "pending_command": "NONE",
        "last_updated": None
    }
}

@app.get("/")
async def health_check():
    return {"status": "active", "service": "Meri Fasal Unified Backend"}

# --- FARM REGISTRATION ---
@app.post("/register", status_code=201)
async def register_farm(farm: FarmRegistration):
    db["farms"][farm.farm_id] = farm
    return {"status": "success", "farm_id": farm.farm_id}

# --- SENSOR UPDATES ---
@app.post("/sensor-update")
async def update_sensors(update: SensorUpdate):
    db["sensors"][update.farm_id] = update
    # Sync IoT moisture if updated via app manually
    db["iot_state"]["moisture"] = update.sensors.moisture
    return {"status": "success"}

# --- AI PIPELINES ---
@app.post("/trigger/am", response_model=AdvisoryResponse)
async def trigger_am(payload: dict = Body(...)):
    farm_id = payload.get("farm_id")
    if not farm_id or farm_id not in db["farms"]:
        raise HTTPException(status_code=404, detail="Farm not found")

    farm = db["farms"][farm_id]
    sensors = db["sensors"].get(farm_id)

    advisory = run_am_pipeline(farm, sensors, db["iot_state"]["moisture"])
    db["advisories"][farm_id] = advisory
    return advisory

@app.post("/trigger/pm", response_model=DiagnosticResponse)
async def trigger_pm(payload: dict = Body(...)):
    farm_id = payload.get("farm_id")
    if not farm_id or farm_id not in db["farms"]:
        raise HTTPException(status_code=404, detail="Farm not found")

    farm = db["farms"][farm_id]
    am_advisory = db["advisories"].get(farm_id)
    current_sensors = db["sensors"].get(farm_id)

    diagnostic = run_pm_pipeline(farm, am_advisory, current_sensors, db["iot_state"]["moisture"])
    db["diagnostics"][farm_id] = diagnostic
    return diagnostic

# --- IOT BRIDGE ENDPOINTS ---
@app.post("/iot/update")
async def iot_update(data: IotUpdate):
    """Arduino calls this via Bridge"""
    db["iot_state"]["moisture"] = data.moisture
    db["iot_state"]["last_updated"] = datetime.now().isoformat()

    # Return pending command to Arduino
    command = db["iot_state"]["pending_command"]
    return {"command": command}

@app.post("/iot/confirm")
async def iot_confirm(cmd: IotCommand):
    """Arduino confirms pump state change"""
    db["iot_state"]["pump_status"] = cmd.action
    db["iot_state"]["pending_command"] = "NONE"
    return {"status": "confirmed"}

@app.get("/iot/status")
async def get_iot_status():
    return db["iot_state"]

@app.post("/iot/control")
async def control_pump(cmd: IotCommand):
    """Flutter app calls this"""
    db["iot_state"]["pending_command"] = cmd.action
    return {"status": f"Command {cmd.action} queued"}
