"""
Heart Disease API Schemas
------------------------
Request and response models for Heart Disease prediction
"""

from pydantic import BaseModel, Field
from src.api.schemas.common_schema import BasePredictionResponse


# ======================
# REQUEST SCHEMA
# ======================
class HeartInput(BaseModel):
    age: int = Field(..., ge=0, example=63)
    sex: int = Field(..., ge=0, le=1, example=1)  # 1 = Male, 0 = Female
    cp: int = Field(..., ge=0, le=4, example=1)   # Chest pain type
    trestbps: float = Field(..., ge=0, example=145)
    chol: float = Field(..., ge=0, example=233)
    fbs: int = Field(..., ge=0, le=1, example=1)
    restecg: int = Field(..., ge=0, le=2, example=2)
    thalach: float = Field(..., ge=0, example=150)
    exang: int = Field(..., ge=0, le=1, example=0)
    oldpeak: float = Field(..., ge=0, example=2.3)
    slope: int = Field(..., ge=0, le=3, example=3)
    ca: int = Field(..., ge=0, le=4, example=0)
    thal: int = Field(..., ge=0, le=7, example=6)


# ======================
# RESPONSE SCHEMA
# ======================
class HeartResponse(BasePredictionResponse):
    """
    Inherits:
    - disease
    - prediction
    - probability
    - risk_level
    """
    pass
