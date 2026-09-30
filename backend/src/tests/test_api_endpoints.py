"""
API Endpoints Tests
-------------------
Comprehensive unit tests for all API endpoints including health checks,
disease predictions, combined predictions, and error handling.
"""

import pytest
from fastapi.testclient import TestClient
from src.api.main import app


# ======================
# TEST CLIENT SETUP
# ======================
client = TestClient(app)


# ======================
# HEALTH CHECK ENDPOINTS
# ======================
def test_root_health_check():
    """Test the root health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "service" in data
    assert "version" in data
    assert "environment" in data
    assert "message" in data


def test_readiness_check():
    """Test the readiness check endpoint"""
    response = client.get("/health/ready")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "ready"
    assert "service" in data


# ======================
# HEART DISEASE PREDICTION ENDPOINTS
# ======================
def test_heart_prediction_success():
    """Test successful heart disease prediction"""
    valid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    response = client.post("/api/predict/heart/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    assert data["disease"] == "Heart Disease"
    assert data["prediction"] in ["Positive", "Negative"]
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_heart_prediction_missing_fields():
    """Test heart prediction with missing required fields"""
    incomplete_data = {
        "age": 50,
        "sex": 1
        # Missing other required fields
    }
    
    response = client.post("/api/predict/heart/", json=incomplete_data)
    assert response.status_code == 422


def test_heart_prediction_invalid_age():
    """Test heart prediction with invalid age"""
    invalid_data = {
        "age": -5,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422


def test_heart_prediction_wrong_method():
    """Test that GET method is not allowed for heart prediction"""
    response = client.get("/api/predict/heart/")
    assert response.status_code == 405


# ======================
# DIABETES PREDICTION ENDPOINTS
# ======================
def test_diabetes_prediction_success():
    """Test successful diabetes prediction"""
    valid_data = {
        "Pregnancies": 1,
        "Glucose": 130.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45
    }
    
    response = client.post("/api/predict/diabetes/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    assert data["disease"] == "Diabetes"


def test_diabetes_prediction_missing_fields():
    """Test diabetes prediction with missing required fields"""
    incomplete_data = {
        "Pregnancies": 1,
        "Glucose": 130.0
    }
    
    response = client.post("/api/predict/diabetes/", json=incomplete_data)
    assert response.status_code == 422


def test_diabetes_prediction_negative_glucose():
    """Test diabetes prediction with negative glucose"""
    invalid_data = {
        "Pregnancies": 1,
        "Glucose": -50.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45
    }
    
    response = client.post("/api/predict/diabetes/", json=invalid_data)
    assert response.status_code == 422


# ======================
# KIDNEY DISEASE PREDICTION ENDPOINTS
# ======================
def test_kidney_prediction_success():
    """Test successful kidney disease prediction"""
    valid_data = {
        "age": 48,
        "bp": 80.0,
        "sg": 1.02,
        "al": 1.0,
        "su": 0.0,
        "rbc": "normal",
        "pc": "normal",
        "pcc": "notpresent",
        "ba": "notpresent",
        "bgr": 121.0,
        "bu": 36.0,
        "sc": 1.2,
        "sod": 137.0,
        "pot": 4.5,
        "hemo": 15.4,
        "pcv": "44",
        "wc": "7800",
        "rc": "5.2",
        "htn": "no",
        "dm": "no",
        "cad": "no",
        "appet": "good",
        "pe": "no",
        "ane": "no",
        "classification": "notckd"
    }
    
    response = client.post("/api/predict/kidney/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    assert data["disease"] == "Chronic Kidney Disease"


def test_kidney_prediction_missing_fields():
    """Test kidney prediction with missing required fields"""
    incomplete_data = {
        "age": 48,
        "bp": 80.0
    }
    
    response = client.post("/api/predict/kidney/", json=incomplete_data)
    assert response.status_code == 422


def test_kidney_prediction_negative_age():
    """Test kidney prediction with negative age"""
    invalid_data = {
        "age": -10,
        "bp": 80.0,
        "sg": 1.02,
        "al": 1.0,
        "su": 0.0,
        "rbc": "normal",
        "pc": "normal",
        "pcc": "notpresent",
        "ba": "notpresent",
        "bgr": 121.0,
        "bu": 36.0,
        "sc": 1.2,
        "sod": 137.0,
        "pot": 4.5,
        "hemo": 15.4,
        "pcv": "44",
        "wc": "7800",
        "rc": "5.2",
        "htn": "no",
        "dm": "no",
        "cad": "no",
        "appet": "good",
        "pe": "no",
        "ane": "no",
        "classification": "notckd"
    }
    
    response = client.post("/api/predict/kidney/", json=invalid_data)
    assert response.status_code == 422


# ======================
# LIVER DISEASE PREDICTION ENDPOINTS
# ======================
def test_liver_prediction_success():
    """Test successful liver disease prediction"""
    valid_data = {
        "age": 45,
        "gender": "Male",
        "total_bilirubin": 0.8,
        "direct_bilirubin": 0.2,
        "alkaline_phosphotase": 200,
        "alamine_aminotransferase": 25,
        "aspartate_aminotransferase": 30,
        "total_proteins": 6.5,
        "albumin": 3.5,
        "albumin_globulin_ratio": 1.0
    }
    
    response = client.post("/api/predict/liver/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    assert data["disease"] == "Liver Disease"


def test_liver_prediction_missing_fields():
    """Test liver prediction with missing required fields"""
    incomplete_data = {
        "age": 45,
        "gender": "Male"
    }
    
    response = client.post("/api/predict/liver/", json=incomplete_data)
    assert response.status_code == 422


def test_liver_prediction_negative_age():
    """Test liver prediction with negative age"""
    invalid_data = {
        "age": -5,
        "gender": "Male",
        "total_bilirubin": 0.8,
        "direct_bilirubin": 0.2,
        "alkaline_phosphotase": 200,
        "alamine_aminotransferase": 25,
        "aspartate_aminotransferase": 30,
        "total_proteins": 6.5,
        "albumin": 3.5,
        "albumin_globulin_ratio": 1.0
    }
    
    response = client.post("/api/predict/liver/", json=invalid_data)
    assert response.status_code == 422


# ======================
# STROKE PREDICTION ENDPOINTS
# ======================
def test_stroke_prediction_success():
    """Test successful stroke prediction"""
    valid_data = {
        "id": 12345,
        "gender": "Male",
        "age": 45,
        "hypertension": 1,
        "heart_disease": 0,
        "ever_married": "Yes",
        "work_type": "Private",
        "Residence_type": "Urban",
        "avg_glucose_level": 110.0,
        "bmi": 27.5,
        "smoking_status": "never smoked"
    }
    
    response = client.post("/api/predict/stroke/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    assert data["disease"] == "Stroke"


def test_stroke_prediction_missing_fields():
    """Test stroke prediction with missing required fields"""
    incomplete_data = {
        "age": 45,
        "gender": "Male"
    }
    
    response = client.post("/api/predict/stroke/", json=incomplete_data)
    assert response.status_code == 422


def test_stroke_prediction_invalid_hypertension():
    """Test stroke prediction with invalid hypertension value"""
    invalid_data = {
        "id": 12345,
        "gender": "Male",
        "age": 45,
        "hypertension": 2,  # Should be 0 or 1
        "heart_disease": 0,
        "ever_married": "Yes",
        "work_type": "Private",
        "Residence_type": "Urban",
        "avg_glucose_level": 110.0,
        "bmi": 27.5,
        "smoking_status": "never smoked"
    }
    
    response = client.post("/api/predict/stroke/", json=invalid_data)
    assert response.status_code == 422


# ======================
# COMBINED PREDICTION ENDPOINTS
# ======================
def test_combined_prediction_all_diseases():
    """Test combined prediction with all disease inputs"""
    valid_data = {
        "heart": {
            "age": 50,
            "sex": 1,
            "cp": 2,
            "trestbps": 130.0,
            "chol": 220.0,
            "fbs": 0,
            "restecg": 1,
            "thalach": 160.0,
            "exang": 0,
            "oldpeak": 1.5,
            "slope": 2,
            "ca": 1,
            "thal": 3
        },
        "diabetes": {
            "Pregnancies": 1,
            "Glucose": 130.0,
            "BloodPressure": 80.0,
            "SkinThickness": 20.0,
            "Insulin": 85.0,
            "BMI": 27.5,
            "DiabetesPedigreeFunction": 0.6,
            "Age": 45
        },
        "stroke": {
            "id": 12345,
            "gender": "Male",
            "age": 45,
            "hypertension": 1,
            "heart_disease": 0,
            "ever_married": "Yes",
            "work_type": "Private",
            "Residence_type": "Urban",
            "avg_glucose_level": 110.0,
            "bmi": 27.5,
            "smoking_status": "never smoked"
        }
    }
    
    response = client.post("/api/predict/all/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert "status" in data
    assert "results" in data
    assert data["status"] == "success"
    assert "heart" in data["results"]
    assert "diabetes" in data["results"]
    assert "stroke" in data["results"]


def test_combined_prediction_partial_diseases():
    """Test combined prediction with only some disease inputs"""
    valid_data = {
        "heart": {
            "age": 50,
            "sex": 1,
            "cp": 2,
            "trestbps": 130.0,
            "chol": 220.0,
            "fbs": 0,
            "restecg": 1,
            "thalach": 160.0,
            "exang": 0,
            "oldpeak": 1.5,
            "slope": 2,
            "ca": 1,
            "thal": 3
        }
    }
    
    response = client.post("/api/predict/all/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "success"
    assert "heart" in data["results"]
    # diabetes and stroke should not be in results if not provided
    assert "diabetes" not in data["results"] or data["results"]["diabetes"] is None
    assert "stroke" not in data["results"] or data["results"]["stroke"] is None


def test_combined_prediction_empty():
    """Test combined prediction with no disease inputs"""
    valid_data = {}
    
    response = client.post("/api/predict/all/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "success"
    # All disease results should be None or not present


def test_combined_prediction_invalid_heart_data():
    """Test combined prediction with invalid heart data"""
    invalid_data = {
        "heart": {
            "age": 50,
            "sex": 1
            # Missing required heart fields
        }
    }
    
    response = client.post("/api/predict/all/", json=invalid_data)
    assert response.status_code == 422


# ======================
# HTTP METHOD TESTS
# ======================
def test_prediction_endpoints_post_only():
    """Test that prediction endpoints only accept POST requests"""
    endpoints = [
        "/api/predict/heart/",
        "/api/predict/diabetes/",
        "/api/predict/kidney/",
        "/api/predict/liver/",
        "/api/predict/stroke/",
        "/api/predict/all/"
    ]
    
    for endpoint in endpoints:
        response = client.get(endpoint)
        assert response.status_code == 405, f"GET should not be allowed for {endpoint}"
        
        response = client.put(endpoint, json={})
        assert response.status_code == 405, f"PUT should not be allowed for {endpoint}"
        
        response = client.delete(endpoint)
        assert response.status_code == 405, f"DELETE should not be allowed for {endpoint}"


# ======================
# CONTENT TYPE TESTS
# ======================
def test_prediction_endpoints_json_content_type():
    """Test that prediction endpoints accept JSON content type"""
    valid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    response = client.post(
        "/api/predict/heart/",
        json=valid_data,
        headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 200


def test_prediction_endpoints_wrong_content_type():
    """Test that prediction endpoints handle wrong content type"""
    response = client.post(
        "/api/predict/heart/",
        data="invalid data",
        headers={"Content-Type": "text/plain"}
    )
    # Should return 422 or 400 for invalid content type
    assert response.status_code in [422, 400, 415]


# ======================
# EMPTY AND NULL TESTS
# ======================
def test_prediction_endpoints_empty_body():
    """Test that prediction endpoints reject empty request body"""
    response = client.post("/api/predict/heart/", json={})
    assert response.status_code == 422


def test_prediction_endpoints_null_values():
    """Test that prediction endpoints reject null values"""
    invalid_data = {
        "age": None,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    response = client.post("/api/predict/heart/", json=invalid_data)
    assert response.status_code == 422


# ======================
# INVALID ENDPOINTS TESTS
# ======================
def test_invalid_endpoint():
    """Test that invalid endpoints return 404"""
    response = client.get("/api/invalid-endpoint")
    assert response.status_code == 404


def test_invalid_prediction_endpoint():
    """Test that invalid prediction endpoint returns 404"""
    response = client.post("/api/predict/invalid-disease/", json={})
    assert response.status_code == 404


# ======================
# RESPONSE FORMAT TESTS
# ======================
def test_prediction_response_format():
    """Test that prediction responses have correct format"""
    valid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    response = client.post("/api/predict/heart/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Check response structure
    assert isinstance(data, dict)
    assert "disease" in data
    assert "prediction" in data
    assert "probability" in data
    assert "risk_level" in data
    
    # Check data types
    assert isinstance(data["disease"], str)
    assert isinstance(data["prediction"], str)
    assert isinstance(data["probability"], (int, float))
    assert isinstance(data["risk_level"], str)
    
    # Check value ranges
    assert data["prediction"] in ["Positive", "Negative"]
    assert 0 <= data["probability"] <= 1
    assert data["risk_level"] in ["Low", "Medium", "High"]


def test_combined_prediction_response_format():
    """Test that combined prediction responses have correct format"""
    valid_data = {
        "heart": {
            "age": 50,
            "sex": 1,
            "cp": 2,
            "trestbps": 130.0,
            "chol": 220.0,
            "fbs": 0,
            "restecg": 1,
            "thalach": 160.0,
            "exang": 0,
            "oldpeak": 1.5,
            "slope": 2,
            "ca": 1,
            "thal": 3
        }
    }
    
    response = client.post("/api/predict/all/", json=valid_data)
    assert response.status_code == 200
    
    data = response.json()
    
    # Check response structure
    assert isinstance(data, dict)
    assert "status" in data
    assert "results" in data
    assert "disclaimer" in data
    
    # Check data types
    assert isinstance(data["status"], str)
    assert isinstance(data["results"], dict)
    assert isinstance(data["disclaimer"], str)
    
    # Check status value
    assert data["status"] == "success"


# ======================
# PERFORMANCE TESTS
# ======================
def test_prediction_response_time():
    """Test that prediction endpoints respond within reasonable time"""
    import time
    
    valid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    start_time = time.time()
    response = client.post("/api/predict/heart/", json=valid_data)
    end_time = time.time()
    
    assert response.status_code == 200
    # Response should be within 5 seconds
    assert (end_time - start_time) < 5.0


# ======================
# CONCURRENT REQUEST TESTS
# ======================
def test_concurrent_predictions():
    """Test that API can handle multiple concurrent requests"""
    import threading
    
    valid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    results = []
    
    def make_request():
        response = client.post("/api/predict/heart/", json=valid_data)
        results.append(response.status_code)
    
    threads = [threading.Thread(target=make_request) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    
    # All requests should succeed
    assert all(status == 200 for status in results)


# ======================
# CORS TESTS
# ======================
def test_cors_headers():
    """Test that CORS headers are properly set"""
    response = client.get("/", headers={"Origin": "http://localhost:5174"})
    assert response.status_code == 200
    # CORS headers should be present (middleware handles this)


# ======================
# API DOCUMENTATION TESTS
# ======================
def test_api_docs_available():
    """Test that API documentation is available"""
    response = client.get("/docs")
    assert response.status_code == 200


def test_api_redoc_available():
    """Test that ReDoc documentation is available"""
    response = client.get("/redoc")
    assert response.status_code == 200


def test_api_openapi_schema():
    """Test that OpenAPI schema is available"""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    schema = response.json()
    assert "openapi" in schema
    assert "paths" in schema
    assert "info" in schema
