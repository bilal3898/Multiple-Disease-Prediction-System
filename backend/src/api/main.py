"""
Main FastAPI Application
-----------------------
- Initializes FastAPI app with configuration from settings
- Registers all disease prediction routes via central router
- Provides health check endpoint
- Configures CORS for frontend integration
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import configuration
from backend.src.config.settings import settings

# Import central API router
from src.api.router import api_router


# ======================
# FASTAPI APP INITIALIZATION
# ======================
app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered system for predicting multiple diseases using Machine Learning",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    docs_url="/docs" if settings.DEBUG else None,  # Disable docs in production
    redoc_url="/redoc" if settings.DEBUG else None  # Disable redoc in production
)


# ======================
# CORS CONFIGURATION
# ======================
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


# ======================
# REGISTER ALL ROUTES
# ======================
app.include_router(api_router, prefix="/api")


# ======================
# HEALTH CHECK ENDPOINT
# ======================
@app.get("/", tags=["Health"])
def health_check():
    """Health check endpoint to verify API is running"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "message": "Multiple Disease Prediction API is operational 🚀"
    }


# ======================
# READINESS CHECK
# ======================
@app.get("/health/ready", tags=["Health"])
def readiness_check():
    """Readiness check for deployment (k8s, etc.)"""
    # Add additional checks here like database connectivity, etc.
    return {
        "status": "ready",
        "service": settings.APP_NAME
    }


# ======================
# LIFECYCLE EVENTS
# ======================
@app.on_event("startup")
async def startup_event():
    """Runs on application startup"""
    if settings.DEBUG:
        print(f"🚀 Starting {settings.APP_NAME} v{settings.APP_VERSION}")
        print(f"📁 Environment: {settings.ENVIRONMENT}")
        print(f"🔗 API URL: http://{settings.HOST}:{settings.PORT}")


@app.on_event("shutdown")
async def shutdown_event():
    """Runs on application shutdown"""
    if settings.DEBUG:
        print(f"👋 Shutting down {settings.APP_NAME}")