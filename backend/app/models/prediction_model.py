from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from backend.app.core.database import Base


class PredictionHistory(Base):
    __tablename__ = "prediction_history"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String(120), index=True)
    location = Column(String(100))
    crop_type = Column(String(100))
    flood_risk = Column(Float)
    drought_risk = Column(Float)
    heatwave_risk = Column(Float)
    crop_yield_risk = Column(Float)
    overall_risk = Column(Float)
    risk_level = Column(String(30))
    created_at = Column(DateTime, default=datetime.utcnow)