import random

def get_market_trends(commodity: str):
    # Simulate Mandi price series for the last 7 days
    base_price = 2100 if commodity == "Wheat" else (1800 if commodity == "Paddy" else 1950)
    prices = []
    for i in range(7):
        prices.append(base_price + random.randint(-50, 50))

    latest = prices[-1]
    prev = prices[-2]
    delta = ((latest - prev) / prev) * 100

    trend = "rising" if delta > 0.5 else ("falling" if delta < -0.5 else "stable")

    advice = "Prices are rising. If your crop is ready, consider harvesting soon." if trend == "rising" else \
             "Market is stable. Focus on quality to ensure best rates."

    return {
        "price_series": [{"date": f"2026-04-{i+1:02d}", "modal_price": p} for i, p in enumerate(prices)],
        "modal_price_latest": latest,
        "trend": trend,
        "delta_pct": round(delta, 2),
        "mandi_advice": advice
    }
