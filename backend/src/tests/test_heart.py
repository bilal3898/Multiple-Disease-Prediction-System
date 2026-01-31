"""
Heart Disease Prediction Tests
-------------------------------
Tests for heart disease prediction endpoint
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
valid_heart_data = {
    "age": 63,
    "sex": 1,
    "cp": 1,
    "trestbps": 145,
    "chol": 233,
    "fbs": 1,
    "restecg": 2,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 2.3,
    "slope": 3,
    "ca": 0,
    "thal": 6
}

# ======================
# SUCCESS TESTS
# ======================
def test_heart_prediction_success():
    """Test successful heart disease prediction with valid data"""
    response = client.post("/api/predict/heart/", json=valid_heart_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check specific values
    assert data["disease"] == "Heart Disease"
    assert data["prediction"] in ["Positive", "Negative"]
    assert isinstance(data["probability"], (int, float))
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_heart_prediction_female_patient():
    """Test heart disease prediction with female patient"""
    female_data = valid_heart_data.copy()
    female_data["sex"] = 0  # Female
    female_data["age"] = 55
    
    response = client.post("/api/predict/heart/", json=female_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Heart Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_heart_prediction_young_patient():
    """Test heart disease prediction with young patient"""
    young_data = valid_heart_data.copy()
    young_data["age"] = 25
    young_data["trestbps"] = 120
    young_data["chol"] = 180
    
    response = client.post("/api/predict/heart/", json=young_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Heart Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_heart_prediction_elderly_patient():
    """Test heart disease prediction with elderly patient"""
    elderly_data = valid_heart_data.copy()
    elderly_data["age"] = 80
    elderly_data["trestbps"] = 160
    elderly_data["chol"] = 280
    
    response = client.post("/api/predict/heart/", json=elderly_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Heart Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# VALIDATION TESTS
# ======================
def test_heart_prediction_missing_fields():
    """Test heart prediction with missing required fields"""
    incomplete_data = {
        "age": 63,
        "sex": 1,
        "cp": 1
        # Missing other required fields
    }
    
    response = client.post("/api/predict/heart/", json=incomplete_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_age():
    """Test heart prediction with invalid age"""
    invalid_data = valid_heart_data.copy()
    invalid_data["age"] = -5  # Negative age
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_sex():
    """Test heart prediction with invalid sex value"""
    invalid_data = valid_heart_data.copy()
    invalid_data["sex"] = 2  # Should be 0 or 1
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_cp():
    """Test heart prediction with invalid chest pain type"""
    invalid_data = valid_heart_data.copy()
    invalid_data["cp"] = 5  # Should be 0-4
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_fbs():
    """Test heart prediction with invalid fasting blood sugar"""
    invalid_data = valid_heart_data.copy()
    invalid_data["fbs"] = 2  # Should be 0 or 1
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_restecg():
    """Test heart prediction with invalid resting ECG"""
    invalid_data = valid_heart_data.copy()
    invalid_data["restecg"] = 3  # Should be 0-2
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_exang():
    """Test heart prediction with invalid exercise induced angina"""
    invalid_data = valid_heart_data.copy()
    invalid_data["exang"] = 2  # Should be 0 or 1
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_slope():
    """Test heart prediction with invalid slope"""
    invalid_data = valid_heart_data.copy()
    invalid_data["slope"] = 4  # Should be 0-3
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_ca():
    """Test heart prediction with invalid number of major vessels"""
    invalid_data = valid_heart_data.copy()
    invalid_data["ca"] = 5  # Should be 0-4
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_invalid_thal():
    """Test heart prediction with invalid thalassemia"""
    invalid_data = valid_heart_data.copy()
    invalid_data["thal"] = 8  # Should be 0-7
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_negative_blood_pressure():
    """Test heart prediction with negative blood pressure"""
    invalid_data = valid_heart_data.copy()
    invalid_data["trestbps"] = -50  # Negative value
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_negative_cholesterol():
    """Test heart prediction with negative cholesterol"""
    invalid_data = valid_heart_data.copy()
    invalid_data["chol"] = -100  # Negative value
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_negative_thalach():
    """Test heart prediction with negative max heart rate"""
    invalid_data = valid_heart_data.copy()
    invalid_data["thalach"] = -50  # Negative value
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_heart_prediction_negative_oldpeak():
    """Test heart prediction with negative oldpeak"""
    invalid_data = valid_heart_data.copy()
    invalid_data["oldpeak"] = -1.0  # Negative value
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422  # Validation error


# ======================
# HTTP METHOD TESTS
# ======================
def test_heart_prediction_get_method():
    """Test that GET method is not allowed for prediction"""
    response = client.get("/api/predict/heart/")
    assert response.status_code == 405  # Method Not Allowed


def test_heart_prediction_put_method():
    """Test that PUT method is not allowed for prediction"""
    response = client.put("/api/predict/heart/", json=valid_heart_data)
    assert response.status_code == 405  # Method Not Allowed


def test_heart_prediction_delete_method():
    """Test that DELETE method is not allowed for prediction"""
    response = client.delete("/api/predict/heart/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# CONTENT TYPE TESTS
# ======================
def test_heart_prediction_wrong_content_type():
    """Test heart prediction with wrong content type"""
    response = client.post(
        "/api/predict/heart/",
        data=str(valid_heart_data),
        headers={"content-type": "text/plain"}
    )
    # Should either work (FastAPI handles JSON) or fail
    assert response.status_code in [200, 422]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_heart_prediction_empty_body():
    """Test heart prediction with empty request body"""
    response = client.post("/api/predict/heart/", json={})
    assert response.status_code == 422  # Validation error


def test_heart_prediction_null_values():
    """Test heart prediction with null values"""
    null_data = {
        "age": None,
        "sex": 1,
        "cp": 1,
        "trestbps": 145,
        "chol": 233,
        "fbs": 1,
        "restecg": 2,
        "thalach": 150,
        "exang": 0,
        "oldpeak": 2.3,
        "slope": 3,
        "ca": 0,
        "thal": 6
    }
    
    response = client.post("/api/predict/heart/", json=null_data)
    assert response.status_code == 422  # Validation error


# ======================
# BOUNDARY VALUE TESTS
# ======================
def test_heart_prediction_boundary_age():
    """Test heart prediction with boundary age values"""
    # Test with age 0 (edge case)
    boundary_data = valid_heart_data.copy()
    boundary_data["age"] = 0
    
    response = client.post("/api/predict/heart/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_heart_prediction_boundary_vitals():
    """Test heart prediction with boundary vital signs"""
    # Test with very high but technically possible values
    boundary_data = valid_heart_data.copy()
    boundary_data["trestbps"] = 300  # Very high BP
    boundary_data["chol"] = 500     # Very high cholesterol
    boundary_data["thalach"] = 250   # Very high max heart rate
    
    response = client.post("/api/predict/heart/", json=boundary_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Heart Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data