"""
Heart Disease Prediction API Route
----------------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.heart_schema import HeartInput, HeartResponse
from src.api.services.prediction_service import predict_heart


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/heart", tags=["Heart Disease"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=HeartResponse)
def predict_heart_disease(data: HeartInput):
    try:
        return predict_heart(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
