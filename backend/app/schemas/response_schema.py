from pydantic import BaseModel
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
