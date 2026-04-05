"""
Heart Disease Prediction API Route
----------------------------------
Thin route that delegates ML logic to prediction_service
"""

from fastapi import APIRouter, HTTPException

from src.api.schemas.heart_schema import HeartInput, HeartResponse
from src.api.services.prediction_service import predict_heart


# ======================
# ROUTER
# ======================
router = APIRouter(prefix="/predict/heart", tags=["Heart Disease"])


# ======================
# PREDICTION ENDPOINT
# ======================
@router.post("/", response_model=HeartResponse)
def predict_heart_endpoint(data: HeartInput):
    """Predict heart disease based on input features"""
    try:
        # Debug: Log received data
        print(f"🫀 DEBUG: Received heart data: {data}")
        print(f"🫀 DEBUG: Data type: {type(data)}")
        
        # Validate all required fields are present
        required_fields = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        for field in required_fields:
            if not hasattr(data, field):
                raise ValueError(f"Missing required field: {field}")
        
        # Delegate prediction logic to service (note: calling the service function, not this function)
        result = predict_heart(data)
        
        print(f"🫀 DEBUG: Heart prediction result: {result}")
        
        return result

    except ValueError as ve:
        print(f"🫀 VALIDATION ERROR: {str(ve)}")
        raise HTTPException(status_code=422, detail=str(ve))
    except Exception as e:
        print(f"🫀 ERROR: Heart prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Heart prediction failed: {str(e)}")
