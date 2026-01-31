"""
Combined Disease Prediction API Route
-------------------------------------
Thin route that predicts multiple diseases in a single request
by delegating logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.combined_schema import (
    CombinedPredictionInput,
    CombinedPredictionResponse
)
from src.api.services.prediction_service import (
    predict_heart,
    predict_diabetes,
    predict_stroke
)


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/all", tags=["Combined Prediction"])


# ======================
# ENDPOINT
# ======================
@router.post("/", response_model=CombinedPredictionResponse)
def predict_all(data: CombinedPredictionInput):
    try:
        results = {}

        if data.heart:
            results["heart"] = predict_heart(data.heart)

        if data.diabetes:
            results["diabetes"] = predict_diabetes(data.diabetes)

        if data.stroke:
            results["stroke"] = predict_stroke(data.stroke)

        return {
            "status": "success",
            "results": results,
            "disclaimer": "This system provides risk prediction only and is not a medical diagnosis."
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
