from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

# --- FARM & SENSORS ---
class Location(BaseModel):
    state: str
    district: str
    commodity: str
    lat: float
    lon: float

class FarmRegistration(BaseModel):
    farm_id: str
    crop: str
    planting_date: str
    language: str
    location: Location

class SensorData(BaseModel):
    moisture: float
    ph: Optional[float] = 7.0
    N: Optional[float] = 0.0
    P: Optional[float] = 0.0
    K: Optional[float] = 0.0

class SensorUpdate(BaseModel):
    farm_id: str
    sensors: SensorData
    sensor_timestamp: str

# --- ADVISORY ---
class CropStage(BaseModel):
    phase: int
    phase_name: str
    days_elapsed: int
    days_into_phase: int
    stage_source: str = "lifecycle_model"
    mandi_active: bool = False

class PriceEntry(BaseModel):
    date: str
    modal_price: float

class PriceData(BaseModel):
    price_series: List[PriceEntry]
    modal_price_latest: float
    trend: str
    delta_pct: float
    mandi_advice: str

class ActionSet(BaseModel):
    today: str
    this_week: str
    avoid: str

class AiRecommendations(BaseModel):
    primary_stress: str
    root_cause: str
    sensor_flags: Optional[List[str]] = []
    stage_mismatch: Optional[str] = None
    advisory_text: str
    recheck_in_days: int
    mandi_advice: Optional[str] = None
    actions: ActionSet

class AdvisoryResponse(BaseModel):
    run_type: str = "am"
    generated_at: str
    next_advisory_at: str
    crop_stage: CropStage
    confidence_score: int
    confidence_label: str
    advisory_regional: str
    price: Optional[PriceData] = None
    ai_recommendations: AiRecommendations
    next_cycle_flags: List[str] = []

# --- DIAGNOSTIC ---
class SensorOutcome(BaseModel):
    morning: float
    evening: float
    delta: float
    outcome: str

class AiDiagnostic(BaseModel):
    outcome_verified: Any  # bool or "partial"
    verification_summary: str
    deviations_detected: List[str] = []
    new_risks: List[str] = []
    next_cycle_flags: List[str] = []
    diagnostic_text: str

class DiagnosticResponse(BaseModel):
    run_type: str = "pm"
    status: str = "success"
    generated_at: str
    am_log_id: str
    outcome_diff: Dict[str, SensorOutcome]
    diagnostic_regional: str
    ai_diagnostic: AiDiagnostic

# --- IOT ---
class IotUpdate(BaseModel):
    moisture: float

class IotCommand(BaseModel):
    action: str
