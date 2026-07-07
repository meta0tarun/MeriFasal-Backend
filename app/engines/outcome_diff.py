def calculate_outcome_diff(am_sensors, pm_sensors):
    """
    Compares morning sensors (AM) with evening sensors (PM)
    to determine if the recommended actions had the desired effect.
    """
    if not am_sensors or not pm_sensors:
        return {}

    diffs = {}
    for key in ['moisture', 'ph', 'N', 'P', 'K']:
        am_val = getattr(am_sensors, key, 0.0)
        pm_val = getattr(pm_sensors, key, 0.0)
        delta = pm_val - am_val

        outcome = "neutral"
        if key == 'moisture':
            if delta > 5: outcome = "improved"
            elif delta < -2: outcome = "declined"

        diffs[key] = {
            "morning": am_val,
            "evening": pm_val,
            "delta": round(delta, 2),
            "outcome": outcome
        }

    return diffs

def verify_diagnostic(diffs, am_advisory):
    """
    Logic to verify if the outcome matches the AI's AM recommendation.
    """
    moisture_diff = diffs.get('moisture', {})
    delta = moisture_diff.get('delta', 0)

    # If AI recommended irrigation (e.g., in advisory text or primary stress)
    recommended_irrigation = "moisture" in am_advisory.ai_recommendations.primary_stress.lower()

    if recommended_irrigation:
        if delta > 10:
            return True, "Irrigation successful. Soil moisture levels have recovered significantly."
        elif delta > 2:
            return "partial", "Irrigation detected but moisture recovery is below optimal levels."
        else:
            return False, "Irrigation failed or insufficient. No significant moisture increase detected."

    return True, "Soil conditions are stable as expected."
