def calculate_confidence(sensors_present: bool, stage_data: bool, market_data: bool):
    score = 0
    if sensors_present: score += 50
    if stage_data: score += 30
    if market_data: score += 20

    label = "high" if score > 80 else ("medium" if score > 50 else "low")
    return score, label
