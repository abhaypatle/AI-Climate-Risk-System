from pathlib import Path

files = {
    "backend/__init__.py": "",
    "backend/app/__init__.py": "",
    "backend/app/api/__init__.py": "",
    "backend/app/services/__init__.py": "",
    "backend/app/schemas/__init__.py": "",
    "backend/app/core/__init__.py": "",

    "requirements.txt": """fastapi
uvicorn[standard]
pydantic
pydantic-settings
requests
python-dotenv
pytest
httpx
""",

    "backend/app/main.py": """from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.routes import router

app = FastAPI(
    title="AI Climate Risk Prediction System",
    version="4.0.0",
    description="AI system for flood, drought, heatwave and crop yield risk prediction."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "status": "running",
        "project": "AI Climate Risk Prediction System",
        "docs": "/docs"
    }
""",

    "backend/app/schemas/request_schema.py": """from pydantic import BaseModel, Field

class ClimateRiskRequest(BaseModel):
    location: str = Field(..., example="Nagpur")
    crop_type: str = Field(..., example="Cotton")
    rainfall_mm: float = Field(..., ge=0, example=120)
    temperature_c: float = Field(..., example=36)
    humidity: float = Field(..., ge=0, le=100, example=78)
    soil_moisture: float = Field(..., ge=0, le=100, example=65)
    wind_speed: float = Field(..., ge=0, example=14)
    ndvi: float = Field(..., ge=-1, le=1, example=0.52)
    river_level_m: float = Field(default=2.5, ge=0)

class AlertRequest(BaseModel):
    phone: str
    location: str
    message: str
""",

    "backend/app/schemas/response_schema.py": """from pydantic import BaseModel
from typing import Dict, List

class ClimateRiskResponse(BaseModel):
    location: str
    crop_type: str
    flood_risk: float
    drought_risk: float
    heatwave_risk: float
    crop_yield_risk: float
    overall_risk: float
    risk_level: str
    explanation: Dict[str, float]
    recommendations: List[str]
""",

    "backend/app/services/risk_model_service.py": """class ClimateRiskModel:
    def _scale(self, value: float, min_v: float, max_v: float) -> float:
        return max(0.0, min(1.0, (value - min_v) / (max_v - min_v)))

    def predict(self, data):
        rainfall = self._scale(data.rainfall_mm, 0, 220)
        temp = self._scale(data.temperature_c, 18, 48)
        humidity = self._scale(data.humidity, 0, 100)
        soil = self._scale(data.soil_moisture, 0, 100)
        wind = self._scale(data.wind_speed, 0, 80)
        river = self._scale(data.river_level_m, 0, 8)
        vegetation_stress = 1 - ((data.ndvi + 1) / 2)

        flood = rainfall * 38 + soil * 20 + humidity * 10 + river * 25 + wind * 7
        drought = temp * 30 + (1 - soil) * 32 + vegetation_stress * 25 + (1 - humidity) * 13
        heatwave = temp * 72 + (1 - humidity) * 18 + wind * 10
        crop_yield = drought * 0.34 + heatwave * 0.22 + flood * 0.18 + vegetation_stress * 100 * 0.26
        overall = flood * 0.30 + drought * 0.25 + heatwave * 0.20 + crop_yield * 0.25

        return {
            "flood_risk": round(min(flood, 100), 2),
            "drought_risk": round(min(drought, 100), 2),
            "heatwave_risk": round(min(heatwave, 100), 2),
            "crop_yield_risk": round(min(crop_yield, 100), 2),
            "overall_risk": round(min(overall, 100), 2),
            "explanation": {
                "rainfall_impact": round(rainfall * 100, 2),
                "temperature_impact": round(temp * 100, 2),
                "humidity_impact": round(humidity * 100, 2),
                "soil_moisture_impact": round(soil * 100, 2),
                "river_level_impact": round(river * 100, 2),
                "vegetation_stress": round(vegetation_stress * 100, 2)
            }
        }

model = ClimateRiskModel()
""",

    "backend/app/services/recommendation_service.py": """def risk_level(score: float) -> str:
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
""",

    "backend/app/services/weather_service.py": """def get_live_weather(city: str) -> dict:
    return {
        "city": city,
        "temperature_c": 32,
        "humidity": 70,
        "rainfall_mm": 12,
        "wind_speed": 10,
        "source": "demo-weather"
    }
""",

    "backend/app/services/alert_service.py": """def send_sms(phone: str, message: str) -> dict:
    return {
        "channel": "sms",
        "phone": phone,
        "message": message,
        "status": "sent-demo"
    }

def send_whatsapp(phone: str, message: str) -> dict:
    return {
        "channel": "whatsapp",
        "phone": phone,
        "message": message,
        "status": "sent-demo"
    }
""",

    "backend/app/services/satellite_service.py": """def analyze_satellite_ndvi(ndvi: float) -> dict:
    if ndvi >= 0.6:
        status = "healthy vegetation"
        stress = "low"
    elif ndvi >= 0.35:
        status = "moderate vegetation"
        stress = "medium"
    else:
        status = "poor vegetation"
        stress = "high"

    return {
        "ndvi": ndvi,
        "vegetation_status": status,
        "crop_stress": stress
    }
""",

    "backend/app/services/chatbot_service.py": """def farmer_assistant(question: str, language: str = "english") -> dict:
    q = question.lower()

    if "rain" in q or "barish" in q:
        answer = "Rainfall risk is possible. Avoid pesticide spraying before rain."
    elif "cotton" in q:
        answer = "For cotton, monitor soil moisture and avoid waterlogging."
    elif "heat" in q or "garmi" in q:
        answer = "During heatwave, irrigate early morning or evening."
    else:
        answer = "Monitor rainfall, temperature, soil moisture and crop stress regularly."

    return {
        "language": language,
        "answer": answer
    }
""",

    "backend/app/api/routes.py": """from fastapi import APIRouter

from backend.app.schemas.request_schema import ClimateRiskRequest, AlertRequest
from backend.app.schemas.response_schema import ClimateRiskResponse
from backend.app.services.risk_model_service import model
from backend.app.services.recommendation_service import risk_level, generate_recommendations
from backend.app.services.weather_service import get_live_weather
from backend.app.services.alert_service import send_sms, send_whatsapp
from backend.app.services.chatbot_service import farmer_assistant
from backend.app.services.satellite_service import analyze_satellite_ndvi

router = APIRouter(tags=["AI Climate Risk"])

@router.get("/health")
def health():
    return {"status": "healthy"}

@router.post("/predict", response_model=ClimateRiskResponse)
def predict_climate_risk(data: ClimateRiskRequest):
    prediction = model.predict(data)
    level = risk_level(prediction["overall_risk"])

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
        "recommendations": generate_recommendations(prediction, data.crop_type)
    }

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
""",
}

for path, code in files.items():
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(code, encoding="utf-8")

print("Project files created successfully.")