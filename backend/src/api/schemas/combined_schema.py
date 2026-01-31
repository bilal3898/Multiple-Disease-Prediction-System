"""
Combined Prediction API Schemas
-------------------------------
Request and response models for /predict/all endpoint
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

from src.api.schemas.heart_schema import HeartInput
from src.api.schemas.diabetes_schema import DiabetesInput
from src.api.schemas.stroke_schema import StrokeInput
from src.api.schemas.common_schema import RiskLevel, PredictionResult

# ======================
# INDIVIDUAL RESULT
# ======================
class SingleDiseaseResult(BaseModel):
    prediction: PredictionResult = Field(example="Positive")
    probability: float = Field(..., ge=0.0, le=1.0, example=0.82)
    risk_level: RiskLevel = Field(example="High")


# ======================
# REQUEST SCHEMA
# ======================
class CombinedPredictionInput(BaseModel):
    """
    Each disease block is OPTIONAL.
    Frontend can send only what it has.
    """
    heart: Optional[HeartInput] = None
    diabetes: Optional[DiabetesInput] = None
    stroke: Optional[StrokeInput] = None


# ======================
# RESPONSE SCHEMA
# ======================
class CombinedPredictionResponse(BaseModel):
    status: str = Field(example="success")

    results: Dict[str, SingleDiseaseResult] = Field(
        example={
            "heart": {
                "prediction": "Negative",
                "probability": 0.21,
                "risk_level": "Low"
            },
            "diabetes": {
                "prediction": "Positive",
                "probability": 0.82,
                "risk_level": "High"
            }
        }
    )

    disclaimer: str = Field(
        default="This system provides risk prediction only and is not a medical diagnosis."
    )
