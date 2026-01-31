"""
Diabetes API Schemas
-------------------
Request and response models for Diabetes prediction
"""

from pydantic import BaseModel, Field
from src.api.schemas.common_schema import BasePredictionResponse


# ======================
# REQUEST SCHEMA
# ======================
class DiabetesInput(BaseModel):
    Pregnancies: int = Field(..., ge=0, example=2)
    Glucose: float = Field(..., ge=0, example=138)
    BloodPressure: float = Field(..., ge=0, example=80)
    SkinThickness: float = Field(..., ge=0, example=25)
    Insulin: float = Field(..., ge=0, example=100)
    BMI: float = Field(..., ge=0, example=32.5)
    DiabetesPedigreeFunction: float = Field(..., ge=0, example=0.627)
    Age: int = Field(..., ge=0, example=45)


# ======================
# RESPONSE SCHEMA
# ======================
class DiabetesResponse(BasePredictionResponse):
    """
    Inherits:
    - disease
    - prediction
    - probability
    - risk_level
    """
    pass
