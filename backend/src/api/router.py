"""
API Router
----------
Central router that aggregates all disease prediction routes
"""

from fastapi import APIRouter

# Import individual route modules
from src.api.routes.heart import router as heart_router
from src.api.routes.diabetes import router as diabetes_router
from src.api.routes.kidney import router as kidney_router
from src.api.routes.liver import router as liver_router
from src.api.routes.stroke import router as stroke_router
from src.api.routes.all_predict import router as combined_router
from src.api.routes.history import router as history_router
from src.api.routes.contact import router as contact_router
from src.api.routes.upload import router as upload_router


# ======================
# MAIN API ROUTER
# ======================
api_router = APIRouter()

# Register routes
api_router.include_router(heart_router)
api_router.include_router(diabetes_router)
api_router.include_router(kidney_router)
api_router.include_router(liver_router)
api_router.include_router(stroke_router)
api_router.include_router(combined_router)
api_router.include_router(history_router)
api_router.include_router(contact_router)
api_router.include_router(upload_router)
