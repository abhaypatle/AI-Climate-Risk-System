from pydantic import BaseModel, Field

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
