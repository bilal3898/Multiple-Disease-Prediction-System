"""
Database Service
-----------------
Handles saving and retrieving predictions from the database
"""

import uuid
from sqlalchemy.orm import Session
from src.models.prediction import PredictionRequest, PredictionResult
from src.config.database import SessionLocal


def get_db() -> Session:
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def save_prediction(disease_type: str, input_data: dict, prediction_result: dict) -> dict:
    """Save prediction request and result to database"""
    db = SessionLocal()
    try:
        # Create prediction request
        prediction_request = PredictionRequest(
            disease_type=disease_type,
            input_data=input_data
        )
        db.add(prediction_request)
        db.flush()  # Get the ID without committing
        
        # Create prediction result
        prediction_result_db = PredictionResult(
            request_id=prediction_request.id,
            prediction=prediction_result["prediction"],
            probability=prediction_result["probability"],
            risk_level=prediction_result["risk_level"],
            model_version="1.0.0"
        )
        db.add(prediction_result_db)
        db.commit()
        
        # Return the saved result with database info
        return {
            **prediction_result,
            "request_id": str(prediction_request.id),
            "result_id": str(prediction_result_db.id),
            "saved_to_database": True
        }
    except Exception as e:
        db.rollback()
        print(f"Error saving prediction to database: {e}")
        # Return original result without database info
        return {
            **prediction_result,
            "saved_to_database": False,
            "error": str(e)
        }
    finally:
        db.close()


def get_prediction_history(limit: int = 50) -> list:
    """Get prediction history from database"""
    db = SessionLocal()
    try:
        results = db.query(
            PredictionRequest, PredictionResult
        ).join(
            PredictionResult, PredictionRequest.id == PredictionResult.request_id
        ).order_by(
            PredictionRequest.created_at.desc()
        ).limit(limit).all()
        
        history = []
        for request, result in results:
            history.append({
                "id": str(request.id),
                "disease_type": request.disease_type,
                "input_data": request.input_data,
                "prediction": result.prediction,
                "probability": result.probability,
                "risk_level": result.risk_level,
                "model_version": result.model_version,
                "created_at": request.created_at.isoformat()
            })
        
        return history
    except Exception as e:
        print(f"Error getting prediction history: {e}")
        return []
    finally:
        db.close()


def get_prediction_by_id(prediction_id: str) -> dict:
    """Get specific prediction by ID"""
    db = SessionLocal()
    try:
        result = db.query(
            PredictionRequest, PredictionResult
        ).join(
            PredictionResult, PredictionRequest.id == PredictionResult.request_id
        ).filter(
            PredictionRequest.id == uuid.UUID(prediction_id)
        ).first()
        
        if not result:
            return None
            
        request, prediction_result = result
        return {
            "id": str(request.id),
            "disease_type": request.disease_type,
            "input_data": request.input_data,
            "prediction": prediction_result.prediction,
            "probability": prediction_result.probability,
            "risk_level": prediction_result.risk_level,
            "model_version": prediction_result.model_version,
            "created_at": request.created_at.isoformat()
        }
    except Exception as e:
        print(f"Error getting prediction by ID: {e}")
        return None
    finally:
        db.close()


def delete_prediction(prediction_id: str) -> bool:
    """Delete prediction by ID"""
    db = SessionLocal()
    try:
        # Delete prediction result first (foreign key constraint)
        prediction_result = db.query(PredictionResult).filter(
            PredictionResult.request_id == uuid.UUID(prediction_id)
        ).first()
        
        if prediction_result:
            db.delete(prediction_result)
        
        # Delete prediction request
        prediction_request = db.query(PredictionRequest).filter(
            PredictionRequest.id == uuid.UUID(prediction_id)
        ).first()
        
        if prediction_request:
            db.delete(prediction_request)
            db.commit()
            return True
        
        return False
    except Exception as e:
        db.rollback()
        print(f"Error deleting prediction: {e}")
        return False
    finally:
        db.close()


def get_prediction_statistics() -> dict:
    """Get prediction statistics"""
    db = SessionLocal()
    try:
        # Total predictions
        total_requests = db.query(PredictionRequest).count()
        
        # Predictions by disease type
        disease_counts = db.query(
            PredictionRequest.disease_type,
            db.func.count(PredictionRequest.id)
        ).group_by(PredictionRequest.disease_type).all()
        
        # Risk level distribution
        risk_counts = db.query(
            PredictionResult.risk_level,
            db.func.count(PredictionResult.id)
        ).group_by(PredictionResult.risk_level).all()
        
        # Positive vs Negative predictions
        prediction_counts = db.query(
            PredictionResult.prediction,
            db.func.count(PredictionResult.id)
        ).group_by(PredictionResult.prediction).all()
        
        return {
            "total_predictions": total_requests,
            "by_disease": {disease: count for disease, count in disease_counts},
            "by_risk_level": {risk: count for risk, count in risk_counts},
            "by_prediction": {pred: count for pred, count in prediction_counts}
        }
    except Exception as e:
        print(f"Error getting prediction statistics: {e}")
        return {
            "total_predictions": 0,
            "by_disease": {},
            "by_risk_level": {},
            "by_prediction": {}
        }
    finally:
        db.close()
