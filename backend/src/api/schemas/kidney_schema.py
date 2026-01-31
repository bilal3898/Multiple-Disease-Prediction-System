"""
Kidney Disease API Schemas
-------------------------
Request and response models for Chronic Kidney Disease prediction
"""

from pydantic import BaseModel, Field
from src.api.schemas.common_schema import BasePredictionResponse


# ======================
# REQUEST SCHEMA
# ======================
class KidneyInput(BaseModel):
    age: int = Field(..., ge=0, example=48)
    bp: float = Field(..., ge=0, example=80)
    sg: float = Field(..., example=1.02)
    al: float = Field(..., ge=0, example=1)
    su: float = Field(..., ge=0, example=0)

    rbc: str = Field(..., example="normal")        # normal / abnormal
    pc: str = Field(..., example="normal")         # normal / abnormal
    pcc: str = Field(..., example="notpresent")    # present / notpresent
    ba: str = Field(..., example="notpresent")     # present / notpresent

    bgr: float = Field(..., ge=0, example=121)
    bu: float = Field(..., ge=0, example=36)
    sc: float = Field(..., ge=0, example=1.2)
    sod: float = Field(..., ge=0, example=137)
    pot: float = Field(..., ge=0, example=4.5)
    hemo: float = Field(..., ge=0, example=15.4)
    pcv: str = Field(..., example="44")              # String for encoder compatibility
    wc: str = Field(..., example="7800")             # String for encoder compatibility
    rc: str = Field(..., example="5.2")             # String for encoder compatibility

    htn: str = Field(..., example="yes")            # yes / no
    dm: str = Field(..., example="no")              # yes / no
    cad: str = Field(..., example="no")             # yes / no
    appet: str = Field(..., example="good")         # good / poor
    pe: str = Field(..., example="no")              # yes / no
    ane: str = Field(..., example="no")             # yes / no
    classification: str = Field(default="notckd", example="notckd")  # For encoder compatibility


# ======================
# RESPONSE SCHEMA
# ======================
class KidneyResponse(BasePredictionResponse):
    """
    Inherits:
    - disease
    - prediction
    - probability
    - risk_level
    """
    pass
