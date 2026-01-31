"""
Kidney Disease Prediction API Route
-----------------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.kidney_schema import KidneyInput, KidneyResponse
from src.api.services.prediction_service import predict_kidney


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/kidney", tags=["Kidney Disease"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=KidneyResponse)
def predict_kidney_disease(data: KidneyInput):
    try:
        return predict_kidney(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
