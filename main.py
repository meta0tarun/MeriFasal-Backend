from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Meri Fasal IoT Bridge")

# Enable CORS for the Flutter app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage (Resets on server restart)
iot_state = {
    "moisture": 0.0,
    "pump_status": "OFF",
    "last_updated": None,
    "pending_command": "NONE"
}

class SensorData(BaseModel):
    moisture: float

class CommandRequest(BaseModel):
    action: str  # "ON" or "OFF"

@app.get("/")
def read_root():
    return {"status": "IoT Bridge Active", "data": iot_state}

# --- ARDUINO ENDPOINTS ---

@app.post("/iot/update")
def update_sensor(data: SensorData):
    """Arduino calls this to upload moisture data and check for commands"""
    iot_state["moisture"] = data.moisture
    iot_state["last_updated"] = datetime.datetime.now().isoformat()

    # Return any pending commands to the Arduino
    command = iot_state["pending_command"]

    # Logic: If Arduino confirms it received the command, we could clear it here
    # For simplicity, we return the command and the Arduino should execute it
    return {"command": command}

@app.post("/iot/confirm")
def confirm_command(req: CommandRequest):
    """Arduino calls this to confirm the pump state changed"""
    iot_state["pump_status"] = req.action
    iot_state["pending_command"] = "NONE"
    return {"status": "ok"}

# --- FLUTTER APP ENDPOINTS ---

@app.get("/iot/status")
def get_status():
    """Flutter app calls this to show real-time moisture and pump state"""
    return iot_state

@app.post("/iot/control")
def control_pump(req: CommandRequest):
    """Flutter app calls this when user taps 'Irrigate'"""
    if req.action not in ["ON", "OFF"]:
        raise HTTPException(status_code=400, detail="Invalid action")

    iot_state["pending_command"] = req.action
    # Status remains PENDING until Arduino confirms via /iot/confirm
    return {"status": f"Command {req.action} queued"}
