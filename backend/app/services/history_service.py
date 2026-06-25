from sqlalchemy.orm import Session

from backend.app.models.prediction_model import PredictionHistory


def save_prediction_history(
    db: Session,
    user_email: str,
    data,
    prediction: dict,
    level: str,
):
    record = PredictionHistory(
        user_email=user_email,
        location=data.location,
        crop_type=data.crop_type,
        flood_risk=prediction["flood_risk"],
        drought_risk=prediction["drought_risk"],
        heatwave_risk=prediction["heatwave_risk"],
        crop_yield_risk=prediction["crop_yield_risk"],
        overall_risk=prediction["overall_risk"],
        risk_level=level,
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


def get_prediction_history(
    db: Session,
    user_email: str,
):
    return (
        db.query(PredictionHistory)
        .filter(PredictionHistory.user_email == user_email)
        .order_by(PredictionHistory.created_at.desc())
        .all()
    )