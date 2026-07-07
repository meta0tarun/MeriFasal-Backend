from datetime import datetime
from ..engines.stage_engine import get_crop_stage
from ..engines.trend import get_market_trends
from ..engines.confidence import calculate_confidence
from ..engines.outcome_diff import calculate_outcome_diff, verify_diagnostic
from ..schemas import AdvisoryResponse, AiRecommendations, ActionSet, DiagnosticResponse, AiDiagnostic, SensorOutcome

def run_am_pipeline(farm, sensors, iot_moisture):
    # 1. Determine Crop Stage
    stage = get_crop_stage(farm.crop, farm.planting_date)

    # 2. Get Market Trends
    market = get_market_trends(farm.location.commodity)

    # 3. AI Reasoning (Simplified for Demo)
    # Use moisture from sensors or IoT
    moisture = sensors.sensors.moisture if sensors else iot_moisture

    primary_stress = "None"
    root_cause = "Optimal conditions"
    actions = ActionSet(
        today="Monitor weather",
        this_week="Continue current schedule",
        avoid="Over-irrigation"
    )

    if moisture < 30:
        primary_stress = "Moisture Deficiency"
        root_cause = "High evapotranspiration / Low soil water retention"
        actions = ActionSet(
            today="Start irrigation immediately (20 mins)",
            this_week="Increase irrigation frequency",
            avoid="Top-dressing fertilizer while dry"
        )

    # 4. Score Confidence
    score, label = calculate_confidence(sensors is not None, stage is not None, market is not None)

    return AdvisoryResponse(
        generated_at=datetime.now().isoformat(),
        next_advisory_at="Tomorrow 06:00 AM",
        crop_stage=stage,
        confidence_score=score,
        confidence_label=label,
        advisory_regional="एआई सलाह तैयार है (AI Advisory is ready)",
        price=market,
        ai_recommendations=AiRecommendations(
            primary_stress=primary_stress,
            root_cause=root_cause,
            advisory_text="Internal AI logic trace...",
            recheck_in_days=1,
            actions=actions
        )
    )

def run_pm_pipeline(farm, am_advisory, current_sensors, iot_moisture):
    # 1. Compare AM vs PM
    # For demo, we assume am_advisory stored the sensors it used
    # Here we just compare current against some threshold

    # Mocking morning sensors for comparison if not available
    class MockSensors:
        def __init__(self, m): self.moisture = m
        def __getattr__(self, name): return 0.0

    pm_moisture = current_sensors.sensors.moisture if current_sensors else iot_moisture
    # Assume it was lower in the morning for the sake of calculation
    am_moisture = pm_moisture - 5

    diffs = calculate_outcome_diff(MockSensors(am_moisture), MockSensors(pm_moisture))
    verified, summary = verify_diagnostic(diffs, am_advisory)

    return DiagnosticResponse(
        generated_at=datetime.now().isoformat(),
        am_log_id="log_" + str(datetime.now().timestamp()),
        outcome_diff={k: SensorOutcome(**v) for k, v in diffs.items()},
        diagnostic_regional="शाम का विश्लेषण पूरा हुआ (Evening analysis complete)",
        ai_diagnostic=AiDiagnostic(
            outcome_verified=verified,
            verification_summary=summary,
            diagnostic_text="Diagnostic logic trace..."
        )
    )
