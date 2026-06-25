def explain_crop_yield_prediction(
    rainfall_mm: float,
    temperature_c: float,
    humidity: float,
    soil_moisture: float,
    ndvi: float,
):
    impacts = {
        "rainfall_impact": min(100, round((rainfall_mm / 150) * 100, 2)),
        "temperature_impact": min(100, round((temperature_c / 45) * 100, 2)),
        "humidity_impact": round(humidity, 2),
        "soil_moisture_impact": round(soil_moisture, 2),
        "vegetation_health_ndvi": round(((ndvi + 1) / 2) * 100, 2),
    }

    sorted_impacts = dict(
        sorted(
            impacts.items(),
            key=lambda item: item[1],
            reverse=True,
        )
    )

    return {
        "explanation_type": "feature_importance_demo",
        "message": "Higher values show stronger influence on crop yield prediction.",
        "feature_importance": sorted_impacts,
    }