from fastapi import APIRouter, Body, HTTPException
from ..schemas import FarmRegistration
from datetime import datetime, timedelta

router = APIRouter(prefix="/demo", tags=["Demo"])

# In-memory store for demo scenarios
SCENARIOS = {
    "SC-02": {
        "planting_offset": 80, # 80 days ago
        "description": "Moisture Deficiency in Wheat"
    },
    "SC-03": {
        "planting_offset": 45,
        "description": "pH Imbalance in Rice"
    },
    "SC-04": {
        "planting_offset": 30,
        "description": "Nutrient Depletion in Maize"
    }
}

@router.post("/load-scenario")
async def load_scenario(payload: dict = Body(...)):
    scenario_id = payload.get("scenario_id", "SC-02")
    if scenario_id not in SCENARIOS:
        raise HTTPException(status_code=404, detail="Scenario not found")

    # In a real app, this would update the database for the demo farm
    config = SCENARIOS[scenario_id]
    target_date = (datetime.now() - timedelta(days=config["planting_offset"])).strftime("%Y-%m-%d")

    return {
        "status": "success",
        "scenario": scenario_id,
        "set_planting_date": target_date,
        "message": f"Server configured for {config['description']}"
    }
