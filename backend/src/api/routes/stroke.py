"""
Stroke Prediction API Route
---------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.stroke_schema import StrokeInput, StrokeResponse
from src.api.services.prediction_service import predict_stroke


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/stroke", tags=["Stroke"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=StrokeResponse)
def predict_stroke_api(data: StrokeInput):
    try:
        return predict_stroke(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
