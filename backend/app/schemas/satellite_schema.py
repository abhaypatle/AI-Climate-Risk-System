from pydantic import BaseModel


class SatelliteAnalysisResponse(BaseModel):
    image_name: str
    vegetation_percentage: float
    water_percentage: float
    barren_land_percentage: float
    risk_level: str