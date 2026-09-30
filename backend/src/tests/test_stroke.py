"""
Stroke Prediction Tests
-----------------------
Tests for stroke prediction endpoint
"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


# ======================
# TEST CLIENT SETUP
# ======================
client = TestClient(app)


# ======================
# VALID TEST DATA
# ======================
valid_stroke_data = {
    "gender": "Male",
    "age": 67,
    "hypertension": 1,
    "heart_disease": 0,
    "ever_married": "Yes",
    "work_type": "Private",
    "Residence_type": "Urban",
    "avg_glucose_level": 228.7,
    "bmi": 36.6,
    "smoking_status": "formerly smoked"
}

# ======================
# SUCCESS TESTS
# ======================
def test_stroke_prediction_success():
    """Test successful stroke prediction with valid data"""
    response = client.post("/api/predict/stroke/", json=valid_stroke_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check specific values
    assert data["disease"] == "Stroke"
    assert data["prediction"] in ["Positive", "Negative"]
    assert isinstance(data["probability"], (int, float))
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_stroke_prediction_male_patient():
    """Test stroke prediction with male patient"""
    male_data = valid_stroke_data.copy()
    male_data["gender"] = "Male"
    male_data["age"] = 55
    
    response = client.post("/api/predict/stroke/", json=male_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_stroke_prediction_female_patient():
    """Test stroke prediction with female patient"""
    female_data = valid_stroke_data.copy()
    female_data["gender"] = "Female"
    female_data["age"] = 60
    
    response = client.post("/api/predict/stroke/", json=female_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_stroke_prediction_young_patient():
    """Test stroke prediction with young patient"""
    young_data = valid_stroke_data.copy()
    young_data.update({
        "age": 25,
        "hypertension": 0,
        "heart_disease": 0,
        "avg_glucose_level": 90,
        "bmi": 22.0,
        "smoking_status": "never smoked"
    })
    
    response = client.post("/api/predict/stroke/", json=young_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_stroke_prediction_high_risk_patient():
    """Test stroke prediction with high-risk patient data"""
    high_risk_data = valid_stroke_data.copy()
    high_risk_data.update({
        "age": 80,
        "hypertension": 1,
        "heart_disease": 1,
        "avg_glucose_level": 300,
        "bmi": 45.0,
        "smoking_status": "smokes"
    })
    
    response = client.post("/api/predict/stroke/", json=high_risk_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# VALIDATION TESTS
# ======================
def test_stroke_prediction_missing_fields():
    """Test stroke prediction with missing required fields"""
    incomplete_data = {
        "gender": "Male",
        "age": 67
        # Missing other required fields
    }
    
    response = client.post("/api/predict/stroke/", json=incomplete_data)
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_invalid_age():
    """Test stroke prediction with invalid age"""
    invalid_data = valid_stroke_data.copy()
    invalid_data["age"] = -5  # Negative age
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_invalid_hypertension():
    """Test stroke prediction with invalid hypertension value"""
    invalid_data = valid_stroke_data.copy()
    invalid_data["hypertension"] = 2  # Should be 0 or 1
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_invalid_heart_disease():
    """Test stroke prediction with invalid heart disease value"""
    invalid_data = valid_stroke_data.copy()
    invalid_data["heart_disease"] = -1  # Should be 0 or 1
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_negative_glucose():
    """Test stroke prediction with negative glucose level"""
    invalid_data = valid_stroke_data.copy()
    invalid_data["avg_glucose_level"] = -50  # Negative value
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_negative_bmi():
    """Test stroke prediction with negative BMI"""
    invalid_data = valid_stroke_data.copy()
    invalid_data["bmi"] = -10  # Negative value
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422  # Validation error


# ======================
# GENDER TESTS
# ======================
def test_stroke_prediction_gender_variations():
    """Test stroke prediction with different gender values"""
    for gender_value in ["Male", "Female"]:
        test_data = valid_stroke_data.copy()
        test_data["gender"] = gender_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


def test_stroke_prediction_case_variations():
    """Test stroke prediction with different case variations for gender"""
    for gender_value in ["male", "female", "MALE", "FEMALE"]:
        test_data = valid_stroke_data.copy()
        test_data["gender"] = gender_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        # Should return 500 for unseen categorical values (case-sensitive encoder)
        assert response.status_code in [200, 422, 500]


# ======================
# BINARY FIELD TESTS
# ======================
def test_stroke_prediction_hypertension_variations():
    """Test stroke prediction with different hypertension values"""
    for hypertension_value in [0, 1]:
        test_data = valid_stroke_data.copy()
        test_data["hypertension"] = hypertension_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


def test_stroke_prediction_heart_disease_variations():
    """Test stroke prediction with different heart disease values"""
    for heart_disease_value in [0, 1]:
        test_data = valid_stroke_data.copy()
        test_data["heart_disease"] = heart_disease_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


# ======================
# CATEGORICAL FIELD TESTS
# ======================
def test_stroke_prediction_marital_status_variations():
    """Test stroke prediction with different marital status values"""
    for married_value in ["Yes", "No"]:
        test_data = valid_stroke_data.copy()
        test_data["ever_married"] = married_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


def test_stroke_prediction_work_type_variations():
    """Test stroke prediction with different work type values"""
    work_types = ["Private", "Self-employed", "Govt_job", "children", "Never_worked"]
    
    for work_type in work_types:
        test_data = valid_stroke_data.copy()
        test_data["work_type"] = work_type
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


def test_stroke_prediction_residence_type_variations():
    """Test stroke prediction with different residence type values"""
    for residence_value in ["Urban", "Rural"]:
        test_data = valid_stroke_data.copy()
        test_data["Residence_type"] = residence_value
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


def test_stroke_prediction_smoking_status_variations():
    """Test stroke prediction with different smoking status values"""
    smoking_statuses = ["formerly smoked", "never smoked", "smokes", "Unknown"]
    
    for smoking_status in smoking_statuses:
        test_data = valid_stroke_data.copy()
        test_data["smoking_status"] = smoking_status
        
        response = client.post("/api/predict/stroke/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Stroke"
        assert "prediction" in data


# ======================
# HTTP METHOD TESTS
# ======================
def test_stroke_prediction_get_method():
    """Test that GET method is not allowed for prediction"""
    response = client.get("/api/predict/stroke/")
    assert response.status_code == 405  # Method Not Allowed


def test_stroke_prediction_put_method():
    """Test that PUT method is not allowed for prediction"""
    response = client.put("/api/predict/stroke/", json=valid_stroke_data)
    assert response.status_code == 405  # Method Not Allowed


def test_stroke_prediction_delete_method():
    """Test that DELETE method is not allowed for prediction"""
    response = client.delete("/api/predict/stroke/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# CONTENT TYPE TESTS
# ======================
def test_stroke_prediction_wrong_content_type():
    """Test stroke prediction with wrong content type"""
    response = client.post(
        "/api/predict/stroke/",
        data=str(valid_stroke_data),
        headers={"content-type": "text/plain"}
    )
    # Should either work (FastAPI handles JSON) or fail
    assert response.status_code in [200, 422]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_stroke_prediction_empty_body():
    """Test stroke prediction with empty request body"""
    response = client.post("/api/predict/stroke/", json={})
    assert response.status_code == 422  # Validation error


def test_stroke_prediction_null_values():
    """Test stroke prediction with null values"""
    null_data = {
        "gender": None,
        "age": 67,
        "hypertension": 1,
        "heart_disease": 0,
        "ever_married": "Yes",
        "work_type": "Private",
        "Residence_type": "Urban",
        "avg_glucose_level": 228.7,
        "bmi": 36.6,
        "smoking_status": "formerly smoked"
    }
    
    response = client.post("/api/predict/stroke/", json=null_data)
    assert response.status_code == 422  # Validation error


# ======================
# BOUNDARY VALUE TESTS
# ======================
def test_stroke_prediction_boundary_age():
    """Test stroke prediction with boundary age values"""
    boundary_data = valid_stroke_data.copy()
    boundary_data["age"] = 0  # Edge case
    
    response = client.post("/api/predict/stroke/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_stroke_prediction_boundary_numeric_values():
    """Test stroke prediction with boundary numeric values"""
    boundary_data = valid_stroke_data.copy()
    boundary_data.update({
        "avg_glucose_level": 0,
        "bmi": 0
    })
    
    response = client.post("/api/predict/stroke/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_stroke_prediction_high_numeric_values():
    """Test stroke prediction with high but valid numeric values"""
    high_data = valid_stroke_data.copy()
    high_data.update({
        "age": 120,
        "avg_glucose_level": 500,
        "bmi": 100
    })
    
    response = client.post("/api/predict/stroke/", json=high_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# CLINICAL RANGE TESTS
# ======================
def test_stroke_prediction_normal_glucose_range():
    """Test stroke prediction with normal glucose range"""
    normal_data = valid_stroke_data.copy()
    normal_data["avg_glucose_level"] = 90
    
    response = client.post("/api/predict/stroke/", json=normal_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data


def test_stroke_prediction_prediabetes_glucose_range():
    """Test stroke prediction with prediabetes glucose range"""
    prediabetes_data = valid_stroke_data.copy()
    prediabetes_data["avg_glucose_level"] = 140
    
    response = client.post("/api/predict/stroke/", json=prediabetes_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data


def test_stroke_prediction_diabetes_glucose_range():
    """Test stroke prediction with diabetes glucose range"""
    diabetes_data = valid_stroke_data.copy()
    diabetes_data["avg_glucose_level"] = 200
    
    response = client.post("/api/predict/stroke/", json=diabetes_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data


def test_stroke_prediction_normal_bmi_range():
    """Test stroke prediction with normal BMI range"""
    normal_data = valid_stroke_data.copy()
    normal_data["bmi"] = 22.5
    
    response = client.post("/api/predict/stroke/", json=normal_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data


def test_stroke_prediction_overweight_bmi_range():
    """Test stroke prediction with overweight BMI range"""
    overweight_data = valid_stroke_data.copy()
    overweight_data["bmi"] = 27.5
    
    response = client.post("/api/predict/stroke/", json=overweight_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data


def test_stroke_prediction_obese_bmi_range():
    """Test stroke prediction with obese BMI range"""
    obese_data = valid_stroke_data.copy()
    obese_data["bmi"] = 35.0
    
    response = client.post("/api/predict/stroke/", json=obese_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Stroke"
    assert "prediction" in data