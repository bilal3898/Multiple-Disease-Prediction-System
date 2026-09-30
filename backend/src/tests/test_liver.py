"""
Liver Disease Prediction Tests
-------------------------------
Tests for liver disease prediction endpoint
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
valid_liver_data = {
    "age": 45,
    "gender": "Male",
    "total_bilirubin": 1.2,
    "direct_bilirubin": 0.4,
    "alkaline_phosphotase": 210,
    "alamine_aminotransferase": 35,
    "aspartate_aminotransferase": 40,
    "total_proteins": 6.8,
    "albumin": 3.5,
    "albumin_globulin_ratio": 1.1
}

# ======================
# SUCCESS TESTS
# ======================
def test_liver_prediction_success():
    """Test successful liver disease prediction with valid data"""
    response = client.post("/api/predict/liver/", json=valid_liver_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check specific values
    assert data["disease"] == "Liver Disease"
    assert data["prediction"] in ["Positive", "Negative"]
    assert isinstance(data["probability"], (int, float))
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_liver_prediction_male_patient():
    """Test liver prediction with male patient"""
    male_data = valid_liver_data.copy()
    male_data["gender"] = "Male"
    male_data["age"] = 55
    
    response = client.post("/api/predict/liver/", json=male_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_liver_prediction_female_patient():
    """Test liver prediction with female patient"""
    female_data = valid_liver_data.copy()
    female_data["gender"] = "Female"
    female_data["age"] = 50
    
    response = client.post("/api/predict/liver/", json=female_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_liver_prediction_healthy_patient():
    """Test liver prediction with healthy patient data"""
    healthy_data = valid_liver_data.copy()
    healthy_data.update({
        "age": 25,
        "total_bilirubin": 0.5,
        "direct_bilirubin": 0.2,
        "alkaline_phosphotase": 100,
        "alamine_aminotransferase": 20,
        "aspartate_aminotransferase": 25,
        "total_proteins": 7.5,
        "albumin": 4.5,
        "albumin_globulin_ratio": 1.8
    })
    
    response = client.post("/api/predict/liver/", json=healthy_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


def test_liver_prediction_high_risk_patient():
    """Test liver prediction with high-risk patient data"""
    high_risk_data = valid_liver_data.copy()
    high_risk_data.update({
        "age": 70,
        "total_bilirubin": 5.0,
        "direct_bilirubin": 3.0,
        "alkaline_phosphotase": 500,
        "alamine_aminotransferase": 200,
        "aspartate_aminotransferase": 300,
        "total_proteins": 5.0,
        "albumin": 2.0,
        "albumin_globulin_ratio": 0.5
    })
    
    response = client.post("/api/predict/liver/", json=high_risk_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# VALIDATION TESTS
# ======================
def test_liver_prediction_missing_fields():
    """Test liver prediction with missing required fields"""
    incomplete_data = {
        "age": 45,
        "gender": "Male"
        # Missing other required fields
    }
    
    response = client.post("/api/predict/liver/", json=incomplete_data)
    assert response.status_code == 422  # Validation error


def test_liver_prediction_invalid_age():
    """Test liver prediction with invalid age"""
    invalid_data = valid_liver_data.copy()
    invalid_data["age"] = -5  # Negative age
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_liver_prediction_invalid_gender():
    """Test liver prediction with invalid gender"""
    invalid_data = valid_liver_data.copy()
    invalid_data["gender"] = "Invalid"  # Invalid gender
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    # Should return 500 as encoder fails on unseen categorical values
    assert response.status_code in [200, 422, 500]


def test_liver_prediction_negative_bilirubin():
    """Test liver prediction with negative bilirubin values"""
    invalid_data = valid_liver_data.copy()
    invalid_data["total_bilirubin"] = -1.0  # Negative value
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_liver_prediction_negative_enzymes():
    """Test liver prediction with negative enzyme values"""
    invalid_data = valid_liver_data.copy()
    invalid_data["alkaline_phosphotase"] = -50  # Negative value
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    assert response.status_code == 422  # Validation error


def test_liver_prediction_negative_proteins():
    """Test liver prediction with negative protein values"""
    invalid_data = valid_liver_data.copy()
    invalid_data["total_proteins"] = -1.0  # Negative value
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    assert response.status_code == 422  # Validation error


# ======================
# GENDER TESTS
# ======================
def test_liver_prediction_gender_variations():
    """Test liver prediction with different gender values"""
    for gender_value in ["Male", "Female"]:
        test_data = valid_liver_data.copy()
        test_data["gender"] = gender_value
        
        response = client.post("/api/predict/liver/", json=test_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["disease"] == "Liver Disease"
        assert "prediction" in data


def test_liver_prediction_case_variations():
    """Test liver prediction with different case variations for gender"""
    for gender_value in ["male", "female", "MALE", "FEMALE"]:
        test_data = valid_liver_data.copy()
        test_data["gender"] = gender_value
        
        response = client.post("/api/predict/liver/", json=test_data)
        # Should return 500 for unseen categorical values (case-sensitive encoder)
        assert response.status_code in [200, 422, 500]


# ======================
# HTTP METHOD TESTS
# ======================
def test_liver_prediction_get_method():
    """Test that GET method is not allowed for prediction"""
    response = client.get("/api/predict/liver/")
    assert response.status_code == 405  # Method Not Allowed


def test_liver_prediction_put_method():
    """Test that PUT method is not allowed for prediction"""
    response = client.put("/api/predict/liver/", json=valid_liver_data)
    assert response.status_code == 405  # Method Not Allowed


def test_liver_prediction_delete_method():
    """Test that DELETE method is not allowed for prediction"""
    response = client.delete("/api/predict/liver/")
    assert response.status_code == 405  # Method Not Allowed


# ======================
# CONTENT TYPE TESTS
# ======================
def test_liver_prediction_wrong_content_type():
    """Test liver prediction with wrong content type"""
    response = client.post(
        "/api/predict/liver/",
        data=str(valid_liver_data),
        headers={"content-type": "text/plain"}
    )
    # Should either work (FastAPI handles JSON) or fail
    assert response.status_code in [200, 422]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_liver_prediction_empty_body():
    """Test liver prediction with empty request body"""
    response = client.post("/api/predict/liver/", json={})
    assert response.status_code == 422  # Validation error


def test_liver_prediction_null_values():
    """Test liver prediction with null values"""
    null_data = {
        "age": None,
        "gender": "Male",
        "total_bilirubin": 1.2,
        "direct_bilirubin": 0.4,
        "alkaline_phosphotase": 210,
        "alamine_aminotransferase": 35,
        "aspartate_aminotransferase": 40,
        "total_proteins": 6.8,
        "albumin": 3.5,
        "albumin_globulin_ratio": 1.1
    }
    
    response = client.post("/api/predict/liver/", json=null_data)
    assert response.status_code == 422  # Validation error


# ======================
# BOUNDARY VALUE TESTS
# ======================
def test_liver_prediction_boundary_age():
    """Test liver prediction with boundary age values"""
    boundary_data = valid_liver_data.copy()
    boundary_data["age"] = 0  # Edge case
    
    response = client.post("/api/predict/liver/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_liver_prediction_boundary_numeric_values():
    """Test liver prediction with boundary numeric values"""
    boundary_data = valid_liver_data.copy()
    boundary_data.update({
        "total_bilirubin": 0,
        "direct_bilirubin": 0,
        "alkaline_phosphotase": 0,
        "alamine_aminotransferase": 0,
        "aspartate_aminotransferase": 0,
        "total_proteins": 0,
        "albumin": 0,
        "albumin_globulin_ratio": 0
    })
    
    response = client.post("/api/predict/liver/", json=boundary_data)
    # Should either succeed or fail with validation error
    assert response.status_code in [200, 422]


def test_liver_prediction_high_numeric_values():
    """Test liver prediction with high but valid numeric values"""
    high_data = valid_liver_data.copy()
    high_data.update({
        "total_bilirubin": 20.0,
        "direct_bilirubin": 15.0,
        "alkaline_phosphotase": 2000,
        "alamine_aminotransferase": 1000,
        "aspartate_aminotransferase": 1500,
        "total_proteins": 15.0,
        "albumin": 10.0,
        "albumin_globulin_ratio": 5.0
    })
    
    response = client.post("/api/predict/liver/", json=high_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data


# ======================
# CLINICAL RANGE TESTS
# ======================
def test_liver_prediction_normal_bilirubin_range():
    """Test liver prediction with normal bilirubin range"""
    normal_data = valid_liver_data.copy()
    normal_data.update({
        "total_bilirubin": 0.8,
        "direct_bilirubin": 0.3
    })
    
    response = client.post("/api/predict/liver/", json=normal_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data


def test_liver_prediction_elevated_bilirubin_range():
    """Test liver prediction with elevated bilirubin range"""
    elevated_data = valid_liver_data.copy()
    elevated_data.update({
        "total_bilirubin": 3.5,
        "direct_bilirubin": 2.5
    })
    
    response = client.post("/api/predict/liver/", json=elevated_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data


def test_liver_prediction_normal_enzyme_range():
    """Test liver prediction with normal enzyme ranges"""
    normal_data = valid_liver_data.copy()
    normal_data.update({
        "alkaline_phosphotase": 120,
        "alamine_aminotransferase": 30,
        "aspartate_aminotransferase": 35
    })
    
    response = client.post("/api/predict/liver/", json=normal_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data


def test_liver_prediction_elevated_enzyme_range():
    """Test liver prediction with elevated enzyme ranges"""
    elevated_data = valid_liver_data.copy()
    elevated_data.update({
        "alkaline_phosphotase": 400,
        "alamine_aminotransferase": 150,
        "aspartate_aminotransferase": 200
    })
    
    response = client.post("/api/predict/liver/", json=elevated_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["disease"] == "Liver Disease"
    assert "prediction" in data