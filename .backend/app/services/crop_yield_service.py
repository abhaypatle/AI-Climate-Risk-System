class CropYieldPredictor:
    def predict(
        self,
        crop_type: str,
        rainfall_mm: float,
        temperature_c: float,
        humidity: float,
        soil_moisture: float,
        ndvi: float,
    ):
        baselines = {
            "cotton": 2.5,
            "wheat": 4.0,
            "rice": 5.0,
            "soybean": 3.0,
            "maize": 4.5,
            "sugarcane": 75.0,
        }

        crop = crop_type.lower()
        baseline = baselines.get(crop, 3.0)

        rainfall_factor = 0.6 if rainfall_mm < 40 else 0.85 if rainfall_mm < 80 else 1.1 if rainfall_mm <= 150 else 0.9
        temp_factor = 1.1 if 24 <= temperature_c <= 34 else 0.9 if 18 <= temperature_c <= 40 else 0.7
        humidity_factor = 1.05 if 50 <= humidity <= 80 else 0.9
        soil_factor = max(0.5, min(1.2, soil_moisture / 70))
        ndvi_factor = max(0.4, min(1.3, (ndvi + 1) / 2))

        predicted_yield = round(
            baseline
            * rainfall_factor
            * temp_factor
            * humidity_factor
            * soil_factor
            * ndvi_factor,
            2,
        )

        risk_score = round(max(0, min(100, 100 - ((predicted_yield / baseline) * 100))), 2)

        if predicted_yield >= baseline:
            status = "Excellent"
        elif predicted_yield >= baseline * 0.8:
            status = "Good"
        elif predicted_yield >= baseline * 0.6:
            status = "Moderate Risk"
        else:
            status = "High Risk"

        return {
            "crop_type": crop_type,
            "baseline_yield_ton_per_hectare": baseline,
            "predicted_yield_ton_per_hectare": predicted_yield,
            "yield_status": status,
            "yield_risk_score": risk_score,
        }


predictor = CropYieldPredictor()


def predict_crop_yield(
    crop_type: str,
    rainfall_mm: float,
    temperature_c: float,
    humidity: float,
    soil_moisture: float,
    ndvi: float,
):
    return predictor.predict(
        crop_type,
        rainfall_mm,
        temperature_c,
        humidity,
        soil_moisture,
        ndvi,
    )