import joblib
import pandas as pd


MODEL_PATH = "models/crop_yield_model.pkl"


def predict_crop_yield_ml(
    crop_type: str,
    rainfall_mm: float,
    temperature_c: float,
    humidity: float,
    soil_moisture: float,
    ndvi: float,
):
    model = joblib.load(MODEL_PATH)

    input_data = pd.DataFrame(
        [
            {
                "crop_type": crop_type,
                "rainfall_mm": rainfall_mm,
                "temperature_c": temperature_c,
                "humidity": humidity,
                "soil_moisture": soil_moisture,
                "ndvi": ndvi,
            }
        ]
    )

    prediction = model.predict(input_data)[0]

    return round(float(prediction), 2)