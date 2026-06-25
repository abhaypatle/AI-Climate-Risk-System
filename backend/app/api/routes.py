import os

from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.core.security import get_current_user_email

from backend.app.schemas.request_schema import ClimateRiskRequest, AlertRequest
from backend.app.schemas.response_schema import ClimateRiskResponse

from backend.app.services.risk_model_service import model
from backend.app.services.recommendation_service import (
    risk_level,
    generate_recommendations,
)

from backend.app.services.weather_service import get_live_weather
from backend.app.services.alert_service import send_sms, send_whatsapp
from backend.app.services.chatbot_service import farmer_assistant

from backend.app.services.satellite_service import analyze_satellite_ndvi
from backend.app.services.satellite_image_service import analyze_satellite_image
from backend.app.services.flood_detection_service import detect_flood_risk

from backend.app.services.history_service import (
    save_prediction_history,
    get_prediction_history,
)

from backend.app.services.crop_yield_service import predict_crop_yield
from backend.app.services.explainability_service import (
    explain_crop_yield_prediction,
)

router = APIRouter(tags=["AI Climate Risk"])


# ==========================================
# HEALTH
# ==========================================

@router.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AI Climate Risk Prediction System"
    }


# ==========================================
# CLIMATE RISK PREDICTION
# ==========================================

@router.post("/predict", response_model=ClimateRiskResponse)
def predict_climate_risk(
    data: ClimateRiskRequest,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user_email)
):
    prediction = model.predict(data)

    level = risk_level(
        prediction["overall_risk"]
    )

    save_prediction_history(
        db=db,
        user_email=user_email,
        data=data,
        prediction=prediction,
        level=level
    )

    return {
        "location": data.location,
        "crop_type": data.crop_type,
        "flood_risk": prediction["flood_risk"],
        "drought_risk": prediction["drought_risk"],
        "heatwave_risk": prediction["heatwave_risk"],
        "crop_yield_risk": prediction["crop_yield_risk"],
        "overall_risk": prediction["overall_risk"],
        "risk_level": level,
        "explanation": prediction["explanation"],
        "recommendations": generate_recommendations(
            prediction,
            data.crop_type
        )
    }


# ==========================================
# PREDICTION HISTORY
# ==========================================

@router.get("/history")
def prediction_history(
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user_email)
):
    return get_prediction_history(
        db,
        user_email
    )


# ==========================================
# CROP YIELD ML
# ==========================================

@router.post("/crop-yield")
def crop_yield_prediction(
    data: ClimateRiskRequest
):
    return predict_crop_yield(
        crop_type=data.crop_type,
        rainfall_mm=data.rainfall_mm,
        temperature_c=data.temperature_c,
        humidity=data.humidity,
        soil_moisture=data.soil_moisture,
        ndvi=data.ndvi
    )


# ==========================================
# EXPLAINABILITY
# ==========================================

@router.post("/crop-yield/explain")
def explain_crop_yield(
    data: ClimateRiskRequest
):
    return explain_crop_yield_prediction(
        rainfall_mm=data.rainfall_mm,
        temperature_c=data.temperature_c,
        humidity=data.humidity,
        soil_moisture=data.soil_moisture,
        ndvi=data.ndvi
    )


# ==========================================
# SATELLITE IMAGE ANALYSIS
# ==========================================

@router.post("/satellite/upload")
async def upload_satellite_image(
    file: UploadFile = File(...)
):
    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return analyze_satellite_image(file_path)


# ==========================================
# FLOOD DETECTION
# ==========================================

@router.post("/satellite/flood-detection")
async def flood_detection(
    file: UploadFile = File(...)
):
    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return detect_flood_risk(file_path)


# ==========================================
# NDVI ANALYSIS
# ==========================================

@router.get("/satellite/ndvi")
def satellite_ndvi(
    ndvi: float
):
    return analyze_satellite_ndvi(ndvi)


# ==========================================
# WEATHER
# ==========================================

@router.get("/weather/{city}")
def weather(city: str):
    return get_live_weather(city)


# ==========================================
# FARMER ASSISTANT
# ==========================================

@router.get("/assistant")
def assistant(
    question: str,
    language: str = "english"
):
    return farmer_assistant(
        question,
        language
    )


# ==========================================
# SMS ALERT
# ==========================================

@router.post("/alerts/sms")
def sms_alert(
    data: AlertRequest
):
    return send_sms(
        data.phone,
        f"{data.location}: {data.message}"
    )


# ==========================================
# WHATSAPP ALERT
# ==========================================

@router.post("/alerts/whatsapp")
def whatsapp_alert(
    data: AlertRequest
):
    return send_whatsapp(
        data.phone,
        f"{data.location}: {data.message}"
    )