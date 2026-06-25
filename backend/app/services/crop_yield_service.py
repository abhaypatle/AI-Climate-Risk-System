from pathlib import Path
import joblib
import pandas as pd

MODEL_PATH = Path("models/crop_yield_model.pkl")


def predict_crop_yield(
    crop_type: str,
    rainfall_mm: float,
    temperature_c: float,
    humidity: float,
    soil_moisture: float,
    ndvi: float,
):
    if not MODEL_PATH.exists():
        return {
            "error": "ML model not found",
            "solution": "Run: python ml\\train_crop_yield_model.py"
        }

    model = joblib.load(MODEL_PATH)

    input_data = pd.DataFrame([
        {
            "crop_type": crop_type,
            "rainfall_mm": rainfall_mm,
            "temperature_c": temperature_c,
            "humidity": humidity,
            "soil_moisture": soil_moisture,
            "ndvi": ndvi,
        }
    ])

    predicted_yield = round(float(model.predict(input_data)[0]), 2)

    return {
        "crop_type": crop_type,
        "predicted_yield_ton_per_hectare": predicted_yield,
        "model": "RandomForestRegressor",
        "status": "ML prediction successful"
    }