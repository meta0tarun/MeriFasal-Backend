from datetime import datetime
from ..data.lifecycle_reference import CROP_LIFECYCLES

def get_crop_stage(crop_type: str, planting_date_str: str):
    try:
        planting_date = datetime.strptime(planting_date_str, "%Y-%m-%d")
        days_elapsed = (datetime.now() - planting_date).days

        lifecycle = CROP_LIFECYCLES.get(crop_type.lower())
        if not lifecycle:
            return None

        current_phase = None
        for i, phase in enumerate(lifecycle["phases"]):
            if phase["start_day"] <= days_elapsed <= phase["end_day"]:
                current_phase = {
                    "phase": i + 1,
                    "phase_name": phase["name"],
                    "days_elapsed": days_elapsed,
                    "days_into_phase": days_elapsed - phase["start_day"],
                    "mandi_active": days_elapsed >= lifecycle["mandi_active_from"]
                }
                break

        # If beyond lifecycle, return last phase
        if not current_phase and days_elapsed > 0:
            last_phase = lifecycle["phases"][-1]
            current_phase = {
                "phase": len(lifecycle["phases"]),
                "phase_name": last_phase["name"],
                "days_elapsed": days_elapsed,
                "days_into_phase": days_elapsed - last_phase["start_day"],
                "mandi_active": True
            }

        return current_phase
    except Exception:
        return None
