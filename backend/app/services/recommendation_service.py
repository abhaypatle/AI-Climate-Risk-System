def risk_level(score: float) -> str:
    if score >= 80:
        return "CRITICAL"
    if score >= 60:
        return "HIGH"
    if score >= 35:
        return "MEDIUM"
    return "LOW"

def generate_recommendations(prediction: dict, crop_type: str) -> list:
    tips = []

    if prediction["flood_risk"] >= 60:
        tips += [
            "Clear drainage channels immediately.",
            "Move seeds, fertilizer and livestock to higher ground.",
            "Avoid pesticide or fertilizer spraying before heavy rainfall."
        ]

    if prediction["drought_risk"] >= 60:
        tips += [
            "Use drip irrigation or sprinkler irrigation.",
            "Apply mulching to reduce water evaporation.",
            f"Use drought-tolerant {crop_type} variety if available."
        ]

    if prediction["heatwave_risk"] >= 60:
        tips += [
            "Irrigate crops early morning or evening.",
            "Use shade nets for sensitive crops.",
            "Avoid fertilizer application during peak afternoon heat."
        ]

    if prediction["crop_yield_risk"] >= 60:
        tips += [
            "Monitor crop stress and NDVI weekly.",
            "Adjust sowing or harvesting schedule using weather forecast.",
            "Contact local agriculture officer for crop-specific advisory."
        ]

    if not tips:
        tips.append("Climate risk is low. Continue normal monitoring.")

    return tips
