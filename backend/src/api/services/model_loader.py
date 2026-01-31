"""
Model Loader
------------
Centralized loader for ML models, scalers, and encoders.
Artifacts are loaded once and reused across all routes.
"""

import os
import joblib


# ======================
# BASE DIRECTORY
# backend/src
# ======================
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)


# ======================
# MODELS
# ======================
heart_model = joblib.load(
    os.path.join(BASE_DIR, "models", "heart_model.pkl")
)

diabetes_model = joblib.load(
    os.path.join(BASE_DIR, "models", "diabetes_model.pkl")
)

kidney_model = joblib.load(
    os.path.join(BASE_DIR, "models", "kidney_model.pkl")
)

liver_model = joblib.load(
    os.path.join(BASE_DIR, "models", "liver_model.pkl")
)

stroke_model = joblib.load(
    os.path.join(BASE_DIR, "models", "stroke_model.pkl")
)


# ======================
# SCALERS
# ======================
heart_scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scalers", "heart_scaler.pkl")
)

diabetes_scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scalers", "diabetes_scaler.pkl")
)

kidney_scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scalers", "kidney_scaler.pkl")
)

liver_scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scalers", "liver_scaler.pkl")
)

stroke_scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scalers", "stroke_scaler.pkl")
)


# ======================
# ENCODERS
# ======================
kidney_encoders = joblib.load(
    os.path.join(BASE_DIR, "models", "encoders", "kidney_encoders.pkl")
)

liver_gender_encoder = joblib.load(
    os.path.join(BASE_DIR, "models", "encoders", "liver_gender_encoder.pkl")
)

stroke_encoders = joblib.load(
    os.path.join(BASE_DIR, "models", "encoders", "stroke_encoders.pkl")
)
