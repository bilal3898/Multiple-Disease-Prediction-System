"""
Model Configuration
-------------------
Central configuration for ML models and thresholds
"""

# ======================
# MODEL NAMES
# ======================
MODEL_NAMES = {
    "heart": "heart_model.pkl",
    "diabetes": "diabetes_model.pkl",
    "kidney": "kidney_model.pkl",
    "liver": "liver_model.pkl",
    "stroke": "stroke_model.pkl",
}

# ======================
# SCALER NAMES
# ======================
SCALER_NAMES = {
    "heart": "heart_scaler.pkl",
    "diabetes": "diabetes_scaler.pkl",
    "kidney": "kidney_scaler.pkl",
    "liver": "liver_scaler.pkl",
    "stroke": "stroke_scaler.pkl",
}

# ======================
# ENCODER NAMES
# ======================
ENCODER_NAMES = {
    "kidney": "kidney_encoders.pkl",
    "liver": "liver_gender_encoder.pkl",
    "stroke": "stroke_encoders.pkl",
}

# ======================
# RISK THRESHOLDS
# ======================
RISK_THRESHOLDS = {
    "low": 0.30,
    "medium": 0.70
}

# ======================
# MODEL VERSIONING
# ======================
MODEL_VERSION = "v1"
