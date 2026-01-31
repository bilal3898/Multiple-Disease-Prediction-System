"""
Diabetes Prediction Tests
-------------------------
Tests for diabetes prediction endpoint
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
valid_diabetes_data = {
    "Pregnancies": 2,
    "Glucose": 138,
    "BloodPressure": 80,
    "SkinThickness": 25,
    "Insulin": 100,
    "BMI": 32.5,
    "DiabetesPedigreeFunction": 0.627,
    "Age": 45
}

# ======================
# SUCCESS TESTS
# ======================
def test_diabetes_prediction_success():
    """Test successful diabetes prediction with valid data"""
    response = client.post("/api/predict/diabetes/", json=valid_diabetes_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check specific values
    assert data["disease"] == "Diabetes"
    assert data["prediction"] in ["Positive", "Negative"]
    assert isinstance(data["probability"], (int, float))
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_diabetes_prediction_edge_case_low_risk():
    """Test diabetes prediction with low-risk data"""
    low_risk_data = {
        "Pregnancies": 0,
        "Glucose": 70,
        "BloodPressure": 60,
        "SkinThickness": 10,
        "Insulin": 15,
        "BMI": 18.5,
        "DiabetesPedigreeFunction": 0.1,
        "Age": 20
    }
    
    response = client.post("/api/predict/diabetes/", json=low_risk_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Diabetes"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_diabetes_prediction_edge_case_high_risk():
    """Test diabetes prediction with high-risk data"""
    high_risk_data = {
        "Pregnancies": 10,
        "Glucose": 200,
        "BloodPressure": 100,
        "SkinThickness": 50,
        "Insulin": 300,
        "BMI": 45.0,
        "DiabetesPedigreeFunction": 2.0,
        "Age": 65
    }
    
    response = client.post("/api/predict/diabetes/", json=high_risk_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Diabetes"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# VALIDATION TESTS
# ======================
def test_diabetes_prediction_missing_fields():
    """Test diabetes prediction with missing required fields"""
    incomplete_data = {
        "Glucose": 138,
        "BloodPressure": 80
        # Missing other required fields
    }
    
    response = client.post("/api/predict/diabetes/", json=incomplete_data)
    assert response.status_code == 422  # Validation error


def test_diabetes_prediction_invalid_glucose():
    """Test diabetes prediction with invalid glucose value"""
    invalid_data = valid_diabetes_data.copy()
    invalid_data["Glucose"] = -50  # Negative value
    
    response = client.post("/api/predict/diabetes/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_diabetes_prediction_invalid_age():
    """Test diabetes prediction with invalid age"""
    invalid_data = valid_diabetes_data.copy()
    invalid_data["Age"] = -5  # Negative age
    
    response = client.post("/api/predict/diabetes/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_diabetes_prediction_zero_values():
    """Test diabetes prediction with zero values where allowed"""
    zero_data = {
        "Pregnancies": 0,
        "Glucose": 0,  # This might be invalid but let's test
        "BloodPressure": 0,
        "SkinThickness": 0,
        "Insulin": 0,
        "BMI": 0,
        "DiabetesPedigreeFunction": 0,
        "Age": 0
    }
    
    response = client.post("/api/predict/diabetes/", json=zero_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


# ======================
# HTTP METHOD TESTS
# ======================
def test_diabetes_prediction_get_method():
    """Test that GET method is not allowed for prediction"""
    response = client.get("/api/predict/diabetes/")
    assert response.status_code == 405  # Method Not Allowed


def test_diabetes_prediction_put_method():
    """Test that PUT method is not allowed for prediction"""
    response = client.put("/api/predict/diabetes/", json=valid_diabetes_data)
    assert response.status_code == 405  # Method Not Allowed


def test_diabetes_prediction_delete_method():
    """Test that DELETE method is not allowed for prediction"""
    response = client.delete("/api/predict/diabetes/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# CONTENT TYPE TESTS
# ======================
def test_diabetes_prediction_wrong_content_type():
    """Test diabetes prediction with wrong content type"""
    response = client.post(
        "/api/predict/diabetes/",
        data=str(valid_diabetes_data),
        headers={"content-type": "text/plain"}
    )
    # Should either work (FastAPI handles JSON) or fail
    assert response.status_code in [200, 422]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_diabetes_prediction_empty_body():
    """Test diabetes prediction with empty request body"""
    response = client.post("/api/predict/diabetes/", json={})
    assert response.status_code == 422  # Validation error


def test_diabetes_prediction_null_values():
    """Test diabetes prediction with null values"""
    null_data = {
        "Pregnancies": None,
        "Glucose": 138,
        "BloodPressure": 80,
        "SkinThickness": 25,
        "Insulin": 100,
        "BMI": 32.5,
        "DiabetesPedigreeFunction": 0.627,
        "Age": 45
    }
    
    response = client.post("/api/predict/diabetes/", json=null_data)
    assert response.status_code == 422  # Validation error