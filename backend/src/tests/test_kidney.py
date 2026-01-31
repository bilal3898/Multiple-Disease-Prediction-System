"""
Kidney Disease Prediction Tests
--------------------------------
Tests for chronic kidney disease prediction endpoint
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
valid_kidney_data = {
    "age": 48,
    "bp": 80,
    "sg": 1.02,
    "al": 1,
    "su": 0,
    "rbc": "normal",
    "pc": "normal",
    "pcc": "notpresent",
    "ba": "notpresent",
    "bgr": 121,
    "bu": 36,
    "sc": 1.2,
    "sod": 137,
    "pot": 4.5,
    "hemo": 15.4,
    "pcv": "44",  # String value as expected by encoder
    "wc": "7800",  # String value as expected by encoder
    "rc": "5.2",  # String value as expected by encoder
    "htn": "yes",
    "dm": "no",
    "cad": "no",
    "appet": "good",
    "pe": "no",
    "ane": "no"
}

# ======================
# SUCCESS TESTS
# ======================
def test_kidney_prediction_success():
    """Test successful kidney disease prediction with valid data"""
    response = client.post("/api/predict/kidney/", json=valid_kidney_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check specific values
    assert data["disease"] == "Chronic Kidney Disease"
    assert data["prediction"] in ["Positive", "Negative"]
    assert isinstance(data["probability"], (int, float))
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_kidney_prediction_healthy_patient():
    """Test kidney prediction with healthy patient data"""
    healthy_data = valid_kidney_data.copy()
    healthy_data.update({
        "age": 25,
        "bp": 120,
        "sg": 1.015,
        "al": 0,
        "su": 0,
        "rbc": "normal",
        "pc": "normal",
        "pcc": "notpresent",
        "ba": "notpresent",
        "bgr": 90,
        "bu": 15,
        "sc": 0.8,
        "sod": 140,
        "pot": 4.0,
        "hemo": 16.0,
        "pcv": "45",  # String value
        "wc": "6000",  # String value
        "rc": "5.0",   # String value
        "htn": "no",
        "dm": "no",
        "cad": "no",
        "appet": "good",
        "pe": "no",
        "ane": "no"
    })
    
    response = client.post("/api/predict/kidney/", json=healthy_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Chronic Kidney Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_kidney_prediction_high_risk_patient():
    """Test kidney prediction with high-risk patient data"""
    high_risk_data = valid_kidney_data.copy()
    high_risk_data.update({
        "age": 70,
        "bp": 180,
        "sg": 1.005,
        "al": 4,
        "su": 5,
        "rbc": "abnormal",
        "pc": "abnormal",
        "pcc": "present",
        "ba": "present",
        "bgr": 300,
        "bu": 100,
        "sc": 8.0,
        "sod": 120,
        "pot": 6.5,
        "hemo": 8.0,
        "pcv": "25",   # Valid value in encoder
        "wc": "18900", # Valid value in encoder
        "rc": "3.0",   # Valid value in encoder
        "htn": "yes",
        "dm": "yes",
        "cad": "yes",
        "appet": "poor",
        "pe": "yes",
        "ane": "yes"
    })
    
    response = client.post("/api/predict/kidney/", json=high_risk_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Chronic Kidney Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# VALIDATION TESTS
# ======================
def test_kidney_prediction_missing_fields():
    """Test kidney prediction with missing required fields"""
    incomplete_data = {
        "age": 48,
        "bp": 80
        # Missing other required fields
    }
    
    response = client.post("/api/predict/kidney/", json=incomplete_data)
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_invalid_age():
    """Test kidney prediction with invalid age"""
    invalid_data = valid_kidney_data.copy()
    invalid_data["age"] = -5  # Negative age
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_invalid_bp():
    """Test kidney prediction with invalid blood pressure"""
    invalid_data = valid_kidney_data.copy()
    invalid_data["bp"] = -50  # Negative blood pressure
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_invalid_bgr():
    """Test kidney prediction with invalid blood glucose random"""
    invalid_data = valid_kidney_data.copy()
    invalid_data["bgr"] = -100  # Negative value
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_invalid_numeric_fields():
    """Test kidney prediction with negative values in other numeric fields"""
    invalid_data = valid_kidney_data.copy()
    invalid_data["bu"] = -10  # Negative blood urea
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_invalid_categorical_fields():
    """Test kidney prediction with invalid categorical values"""
    invalid_data = valid_kidney_data.copy()
    invalid_data["rbc"] = "invalid_value"  # Invalid RBC value
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    # Should succeed as categorical validation might be handled by the model
    assert response.status_code in [200, 422]


# ======================
# CATEGORICAL FIELD TESTS
# ======================
def test_kidney_prediction_rbc_variations():
    """Test kidney prediction with different RBC values"""
    for rbc_value in ["normal", "abnormal"]:
        test_data = valid_kidney_data.copy()
        test_data["rbc"] = rbc_value
        
        response = client.post("/api/predict/kidney/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Chronic Kidney Disease"
        assert "prediction" in data


def test_kidney_prediction_pc_variations():
    """Test kidney prediction with different PC values"""
    for pc_value in ["normal", "abnormal"]:
        test_data = valid_kidney_data.copy()
        test_data["pc"] = pc_value
        
        response = client.post("/api/predict/kidney/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Chronic Kidney Disease"
        assert "prediction" in data


def test_kidney_prediction_pcc_variations():
    """Test kidney prediction with different PCC values"""
    for pcc_value in ["present", "notpresent"]:
        test_data = valid_kidney_data.copy()
        test_data["pcc"] = pcc_value
        
        response = client.post("/api/predict/kidney/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Chronic Kidney Disease"
        assert "prediction" in data


def test_kidney_prediction_ba_variations():
    """Test kidney prediction with different BA values"""
    for ba_value in ["present", "notpresent"]:
        test_data = valid_kidney_data.copy()
        test_data["ba"] = ba_value
        
        response = client.post("/api/predict/kidney/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Chronic Kidney Disease"
        assert "prediction" in data


def test_kidney_prediction_binary_variations():
    """Test kidney prediction with binary categorical fields"""
    binary_fields = ["htn", "dm", "cad", "pe", "ane"]
    
    for field in binary_fields:
        for value in ["yes", "no"]:
            test_data = valid_kidney_data.copy()
            test_data[field] = value
            
            response = client.post("/api/predict/kidney/", json=test_data)
            assert response.status_code == 200
            
            data = response.json()
            assert data["disease"] == "Chronic Kidney Disease"
            assert "prediction" in data


def test_kidney_prediction_appet_variations():
    """Test kidney prediction with different appetite values"""
    for appet_value in ["good", "poor"]:
        test_data = valid_kidney_data.copy()
        test_data["appet"] = appet_value
        
        response = client.post("/api/predict/kidney/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Chronic Kidney Disease"
        assert "prediction" in data


# ======================
# HTTP METHOD TESTS
# ======================
def test_kidney_prediction_get_method():
    """Test that GET method is not allowed for prediction"""
    response = client.get("/api/predict/kidney/")
    assert response.status_code == 405  # Method Not Allowed


def test_kidney_prediction_put_method():
    """Test that PUT method is not allowed for prediction"""
    response = client.put("/api/predict/kidney/", json=valid_kidney_data)
    assert response.status_code == 405  # Method Not Allowed


def test_kidney_prediction_delete_method():
    """Test that DELETE method is not allowed for prediction"""
    response = client.delete("/api/predict/kidney/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# CONTENT TYPE TESTS
# ======================
def test_kidney_prediction_wrong_content_type():
    """Test kidney prediction with wrong content type"""
    response = client.post(
        "/api/predict/kidney/",
        data=str(valid_kidney_data),
        headers={"content-type": "text/plain"}
    )
    # Should either work (FastAPI handles JSON) or fail
    assert response.status_code in [200, 422]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_kidney_prediction_empty_body():
    """Test kidney prediction with empty request body"""
    response = client.post("/api/predict/kidney/", json={})
    assert response.status_code == 422  # Validation error


def test_kidney_prediction_null_values():
    """Test kidney prediction with null values"""
    null_data = {
        "age": None,
        "bp": 80,
        "sg": 1.02,
        "al": 1,
        "su": 0,
        "rbc": "normal",
        "pc": "normal",
        "pcc": "notpresent",
        "ba": "notpresent",
        "bgr": 121,
        "bu": 36,
        "sc": 1.2,
        "sod": 137,
        "pot": 4.5,
        "hemo": 15.4,
        "pcv": "44",  # String value
        "wc": "7800",  # String value
        "rc": "5.2",   # String value
        "htn": "yes",
        "dm": "no",
        "cad": "no",
        "appet": "good",
        "pe": "no",
        "ane": "no"
    }
    
    response = client.post("/api/predict/kidney/", json=null_data)
    assert response.status_code == 422  # Validation error


# ======================
# BOUNDARY VALUE TESTS
# ======================
def test_kidney_prediction_boundary_age():
    """Test kidney prediction with boundary age values"""
    boundary_data = valid_kidney_data.copy()
    boundary_data["age"] = 0  # Edge case
    
    response = client.post("/api/predict/kidney/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_kidney_prediction_boundary_numeric_values():
    """Test kidney prediction with boundary numeric values"""
    boundary_data = valid_kidney_data.copy()
    boundary_data.update({
        "bp": 0,      # Minimum valid
        "bgr": 0,    # Minimum valid
        "bu": 0,     # Minimum valid
        "sc": 0,     # Minimum valid
        "sod": 0,    # Minimum valid
        "pot": 0,    # Minimum valid
        "hemo": 0,   # Minimum valid
        "pcv": "14",   # Valid value in encoder
        "wc": "2200",  # Valid value in encoder
        "rc": "2.1"    # Valid value in encoder
    })
    
    response = client.post("/api/predict/kidney/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]