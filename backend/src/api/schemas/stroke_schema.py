"""
Stroke API Schemas
------------------
Request and response models for Stroke prediction
"""

from pydantic import BaseModel, Field
from src.api.schemas.common_schema import BasePredictionResponse


# ======================
# REQUEST SCHEMA
# ======================
class StrokeInput(BaseModel):
    gender: str = Field(
        ...,
        example="Male",
        description="Patient gender: Male or Female"
    )

    age: float = Field(
        ...,
        ge=0,
        example=67,
        description="Age of the patient"
    )

    hypertension: int = Field(
        ...,
        ge=0,
        le=1,
        example=1,
        description="0 = No, 1 = Yes"
    )

    heart_disease: int = Field(
        ...,
        ge=0,
        le=1,
        example=0,
        description="0 = No, 1 = Yes"
    )

    ever_married: str = Field(
        ...,
        example="Yes",
        description="Marital status: Yes or No"
    )

    work_type: str = Field(
        ...,
        example="Private",
        description="Type of employment"
    )

    Residence_type: str = Field(
        ...,
        example="Urban",
        description="Urban or Rural"
    )

    avg_glucose_level: float = Field(
        ...,
        ge=0,
        example=228.7,
        description="Average glucose level"
    )

    bmi: float = Field(
        ...,
        ge=0,
        example=36.6,
        description="Body Mass Index"
    )

    smoking_status: str = Field(
        ...,
        example="formerly smoked",
        description="Smoking status"
    )

    id: int = Field(default=0, description="ID field for scaler compatibility")


# ======================
# RESPONSE SCHEMA
# ======================
class StrokeResponse(BasePredictionResponse):
    """
    Inherits:
    - disease
    - prediction
    - probability
    - risk_level
    """
    pass
