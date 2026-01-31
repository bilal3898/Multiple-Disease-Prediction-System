"""
History API Routes
------------------
Endpoints for retrieving prediction history and statistics
"""

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from src.api.services.database_service import (
    get_prediction_history, 
    get_prediction_by_id,
    delete_prediction,
    get_prediction_statistics,
    get_db
)

router = APIRouter(prefix="/history", tags=["History"])


@router.get("/")
def get_history(limit: int = 50, db: Session = Depends(get_db)):
    """Get prediction history"""
    try:
        history = get_prediction_history(limit)
        return {
            "success": True,
            "data": history,
            "total": len(history)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/statistics")
def get_statistics(db: Session = Depends(get_db)):
    """Get prediction statistics"""
    try:
        stats = get_prediction_statistics()
        return {
            "success": True,
            "data": stats
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{prediction_id}")
def get_prediction_details(prediction_id: str, db: Session = Depends(get_db)):
    """Get specific prediction details"""
    try:
        prediction = get_prediction_by_id(prediction_id)
        if not prediction:
            raise HTTPException(status_code=404, detail="Prediction not found")
        
        return {
            "success": True,
            "data": prediction
        }
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid prediction ID format")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{prediction_id}")
def delete_prediction_record(prediction_id: str, db: Session = Depends(get_db)):
    """Delete prediction record"""
    try:
        success = delete_prediction(prediction_id)
        if not success:
            raise HTTPException(status_code=404, detail="Prediction not found")
        
        return {
            "success": True,
            "message": "Prediction deleted successfully"
        }
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid prediction ID format")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
