from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.core.security import get_current_user_email

from backend.app.schemas.request_schema import ClimateRiskRequest, AlertRequest
from backend.app.schemas.response_schema import ClimateRiskResponse

from backend.app.services.risk_model_service import model
from backend.app.services.recommendation_service import risk_level, generate_recommendations
from backend.app.services.weather_service import get_live_weather
from backend.app.services.alert_service import send_sms, send_whatsapp
from backend.app.services.chatbot_service import farmer_assistant
from backend.app.services.satellite_service import analyze_satellite_ndvi
from backend.app.services.history_service import (
    save_prediction_history,
    get_prediction_history,
)

router = APIRouter(tags=["AI Climate Risk"])


@router.get("/health")
def health():
    return {"status": "healthy"}


@router.post("/predict", response_model=ClimateRiskResponse)
def predict_climate_risk(
    data: ClimateRiskRequest,
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user_email),
):
    prediction = model.predict(data)
    level = risk_level(prediction["overall_risk"])

    save_prediction_history(db, user_email, data, prediction, level)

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
        "recommendations": generate_recommendations(prediction, data.crop_type),
    }


@router.get("/history")
def prediction_history(
    db: Session = Depends(get_db),
    user_email: str = Depends(get_current_user_email),
):
    return get_prediction_history(db, user_email)


@router.get("/weather/{city}")
def weather(city: str):
    return get_live_weather(city)


@router.get("/satellite/ndvi")
def satellite_ndvi(ndvi: float):
    return analyze_satellite_ndvi(ndvi)


@router.get("/assistant")
def assistant(question: str, language: str = "english"):
    return farmer_assistant(question, language)


@router.post("/alerts/sms")
def sms_alert(data: AlertRequest):
    return send_sms(data.phone, f"{data.location}: {data.message}")


@router.post("/alerts/whatsapp")
def whatsapp_alert(data: AlertRequest):
    return send_whatsapp(data.phone, f"{data.location}: {data.message}")