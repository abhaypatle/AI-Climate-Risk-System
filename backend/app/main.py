from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.routes import router
from backend.app.api.auth_routes import router as auth_router

from backend.app.core.database import Base, engine
from backend.app.models.user_model import User
from backend.app.models.prediction_model import PredictionHistory

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Climate Risk Prediction System",
    version="4.0.0",
    description="AI system for flood, drought, heatwave, crop yield risk prediction, authentication and prediction history."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "status": "running",
        "project": "AI Climate Risk Prediction System",
        "version": "4.0.0",
        "phase": "Phase 2 enabled",
        "docs": "/docs"
    }
