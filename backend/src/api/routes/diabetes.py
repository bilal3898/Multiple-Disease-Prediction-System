"""
Diabetes Prediction API Route
-----------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.diabetes_schema import DiabetesInput, DiabetesResponse
from src.api.services.prediction_service import predict_diabetes


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/diabetes", tags=["Diabetes"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=DiabetesResponse)
def predict_diabetes_api(data: DiabetesInput):
    try:
        return predict_diabetes(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
