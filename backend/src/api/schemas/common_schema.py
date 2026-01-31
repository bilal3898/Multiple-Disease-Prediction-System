"""
Common API Schemas
------------------
Shared Pydantic models used across multiple disease prediction APIs
"""

from pydantic import BaseModel, Field
from enum import Enum


# ======================
# ENUMS
# ======================
class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class PredictionResult(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"


# ======================
# BASE RESPONSE
# ======================
class BasePredictionResponse(BaseModel):
    disease: str = Field(..., example="Heart Disease")
    prediction: PredictionResult = Field(..., example="Positive")
    probability: float = Field(..., ge=0.0, le=1.0, example=0.82)
    risk_level: RiskLevel = Field(..., example="High")


# ======================
# COMMON DISCLAIMER
# ======================
class Disclaimer(BaseModel):
    disclaimer: str = Field(
        default="This system provides risk prediction only and is not a medical diagnosis."
    )


# ======================
# HEALTH CHECK RESPONSE
# ======================
class HealthResponse(BaseModel):
    status: str = Field(example="OK")
    message: str = Field(example="Multiple Disease Prediction API is running 🚀")
