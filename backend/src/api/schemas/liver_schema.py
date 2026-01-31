"""
Liver Disease API Schemas
------------------------
Request and response models for Liver Disease prediction (ILPD)
"""

from pydantic import BaseModel, Field
from src.api.schemas.common_schema import BasePredictionResponse


# ======================
# REQUEST SCHEMA
# ======================
class LiverInput(BaseModel):
    age: int = Field(..., ge=0, example=45)

    gender: str = Field(
        ...,
        example="Male",
        description="Patient gender: Male or Female"
    )

    total_bilirubin: float = Field(..., ge=0, example=1.2)
    direct_bilirubin: float = Field(..., ge=0, example=0.4)
    alkaline_phosphotase: float = Field(..., ge=0, example=210)
    alamine_aminotransferase: float = Field(..., ge=0, example=35)
    aspartate_aminotransferase: float = Field(..., ge=0, example=40)
    total_proteins: float = Field(..., ge=0, example=6.8)
    albumin: float = Field(..., ge=0, example=3.5)
    albumin_globulin_ratio: float = Field(..., ge=0, example=1.1)


# ======================
# RESPONSE SCHEMA
# ======================
class LiverResponse(BasePredictionResponse):
    """
    Inherits:
    - disease
    - prediction
    - probability
    - risk_level
    """
    pass
