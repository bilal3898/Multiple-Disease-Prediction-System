"""
Prediction Service
------------------
Contains core ML inference logic for all diseases.
Routes should call these functions instead of directly
using ML models.
"""

import numpy as np
from src.config.model_config import RISK_THRESHOLDS
from src.api.services.model_loader import (
    heart_model, heart_scaler,
    diabetes_model, diabetes_scaler,
    kidney_model, kidney_scaler, kidney_encoders,
    liver_model, liver_scaler, liver_gender_encoder,
    stroke_model, stroke_scaler, stroke_encoders
)
from src.api.services.database_service import save_prediction


# ======================
# COMMON RISK LOGIC
# ======================
def get_risk_level(prob):
    if prob < RISK_THRESHOLDS["low"]:
        return "Low"
    elif prob < RISK_THRESHOLDS["medium"]:
        return "Medium"
    return "High"


# ======================
# HEART PREDICTION
# ======================
def predict_heart(data) -> dict:
    input_data = np.array([[
        data.age, data.sex, data.cp, data.trestbps, data.chol,
        data.fbs, data.restecg, data.thalach, data.exang,
        data.oldpeak, data.slope, data.ca, data.thal
    ]])

    scaled = heart_scaler.transform(input_data)
    pred = heart_model.predict(scaled)[0]
    prob = heart_model.predict_proba(scaled)[0][1]

    result = {
        "disease": "Heart Disease",
        "prediction": "Positive" if pred == 1 else "Negative",
        "probability": round(prob, 4),
        "risk_level": get_risk_level(prob)
    }
    
    # Save to database
    input_dict = {
        "age": data.age, "sex": data.sex, "cp": data.cp, "trestbps": data.trestbps,
        "chol": data.chol, "fbs": data.fbs, "restecg": data.restecg, "thalach": data.thalach,
        "exang": data.exang, "oldpeak": data.oldpeak, "slope": data.slope, "ca": data.ca, "thal": data.thal
    }
    
    return save_prediction("Heart Disease", input_dict, result)


# ======================
# DIABETES PREDICTION
# ======================
def predict_diabetes(data) -> dict:
    input_data = np.array([[
        data.Pregnancies, data.Glucose, data.BloodPressure,
        data.SkinThickness, data.Insulin, data.BMI,
        data.DiabetesPedigreeFunction, data.Age
    ]])

    scaled = diabetes_scaler.transform(input_data)
    pred = diabetes_model.predict(scaled)[0]
    prob = diabetes_model.predict_proba(scaled)[0][1]

    return {
        "disease": "Diabetes",
        "prediction": "Positive" if pred == 1 else "Negative",
        "probability": round(prob, 4),
        "risk_level": get_risk_level(prob)
    }


# ======================
# KIDNEY PREDICTION
# ======================
def predict_kidney(data) -> dict:
    # Only encode categorical fields that exist in the schema
    categorical_fields = ['rbc', 'pc', 'pcc', 'ba', 'pcv', 'wc', 'rc', 'htn', 'dm', 'cad', 'appet', 'pe', 'ane', 'classification']
    
    try:
        encoded = []
        for col in categorical_fields:
            value = getattr(data, col)
            try:
                # Handle unseen labels by using a default value
                if value in kidney_encoders[col].classes_:
                    encoded_val = kidney_encoders[col].transform([value])[0]
                else:
                    # For unseen labels, use the most common class or 0
                    encoded_val = 0
                    print(f"⚠️ Kidney: Unseen label '{value}' for field '{col}', using default")
                encoded.append(encoded_val)
            except Exception as e:
                print(f"⚠️ Kidney: Error encoding {col}={value}: {e}")
                encoded.append(0)  # Default value
    except Exception as e:
        print(f"Error encoding kidney categorical fields: {e}")
        raise ValueError(f"Missing or invalid categorical field: {str(e)}")

    numeric = [
        data.age, data.bp, data.sg, data.al, data.su,
        data.bgr, data.bu, data.sc, data.sod, data.pot,
        data.hemo
        # Note: pcv, wc, rc are now strings and handled in encoding
    ]

    try:
        input_data = np.array([numeric + encoded])
        scaled = kidney_scaler.transform(input_data)
        pred = kidney_model.predict(scaled)[0]
        prob = kidney_model.predict_proba(scaled)[0][1]
    except Exception as e:
        print(f"Error in kidney prediction: {e}")
        raise ValueError(f"Kidney prediction failed: {str(e)}")

    return {
        "disease": "Chronic Kidney Disease",
        "prediction": "Positive" if pred == 1 else "Negative",
        "probability": round(prob, 4),
        "risk_level": get_risk_level(prob)
    }


# ======================
# LIVER PREDICTION
# ======================
def predict_liver(data) -> dict:
    gender_encoded = liver_gender_encoder.transform([data.gender])[0]

    input_data = np.array([[
        data.age, gender_encoded,
        data.total_bilirubin, data.direct_bilirubin,
        data.alkaline_phosphotase, data.alamine_aminotransferase,
        data.aspartate_aminotransferase, data.total_proteins,
        data.albumin, data.albumin_globulin_ratio
    ]])

    scaled = liver_scaler.transform(input_data)
    pred = liver_model.predict(scaled)[0]
    prob = liver_model.predict_proba(scaled)[0][1]

    return {
        "disease": "Liver Disease",
        "prediction": "Positive" if pred == 1 else "Negative",
        "probability": round(prob, 4),
        "risk_level": get_risk_level(prob)
    }


# ======================
# STROKE PREDICTION
# ======================
def predict_stroke(data) -> dict:
    input_data = np.array([[
        data.id,  # ID field for scaler compatibility
        stroke_encoders["gender"].transform([data.gender])[0],
        data.age,
        data.hypertension,
        data.heart_disease,
        stroke_encoders["ever_married"].transform([data.ever_married])[0],
        stroke_encoders["work_type"].transform([data.work_type])[0],
        stroke_encoders["Residence_type"].transform([data.Residence_type])[0],
        data.avg_glucose_level,
        data.bmi,
        stroke_encoders["smoking_status"].transform([data.smoking_status])[0]
    ]])

    scaled = stroke_scaler.transform(input_data)
    pred = stroke_model.predict(scaled)[0]
    prob = stroke_model.predict_proba(scaled)[0][1]

    return {
        "disease": "Stroke",
        "prediction": "Positive" if pred == 1 else "Negative",
        "probability": round(prob, 4),
        "risk_level": get_risk_level(prob)
    }
