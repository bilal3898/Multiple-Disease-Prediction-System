"""
Liver Disease Prediction API Route
----------------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.liver_schema import LiverInput, LiverResponse
from src.api.services.prediction_service import predict_liver


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/liver", tags=["Liver Disease"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=LiverResponse)
def predict_liver_disease(data: LiverInput):
    try:
        return predict_liver(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
