"""
Input Validation Tests
----------------------
Unit tests for Pydantic schema validation across all disease prediction inputs.
Tests field validation, type checking, range validation, and constraint enforcement.
"""

import pytest
from pydantic import ValidationError


# ======================
# SCHEMA IMPORTS
# ======================
from src.api.schemas.heart_schema import HeartInput
from src.api.schemas.diabetes_schema import DiabetesInput
from src.api.schemas.kidney_schema import KidneyInput
from src.api.schemas.liver_schema import LiverInput
from src.api.schemas.stroke_schema import StrokeInput
from src.api.schemas.combined_schema import CombinedPredictionInput


# ======================
# HEART INPUT VALIDATION TESTS
# ======================
def test_heart_input_valid_data():
    """Test heart input validation with valid data"""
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
    
    heart_input = HeartInput(**valid_data)
    assert heart_input.age == 50
    assert heart_input.sex == 1
    assert heart_input.cp == 2


def test_heart_input_missing_required_field():
    """Test heart input validation with missing required field"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        # Missing other required fields
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert len(errors) > 0
    assert any("field required" in str(error).lower() for error in errors)


def test_heart_input_invalid_age_negative():
    """Test heart input validation with negative age"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("age" in str(error).lower() for error in errors)


def test_heart_input_invalid_sex():
    """Test heart input validation with invalid sex value"""
    invalid_data = {
        "age": 50,
        "sex": 2,  # Should be 0 or 1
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
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("sex" in str(error).lower() for error in errors)


def test_heart_input_invalid_cp_range():
    """Test heart input validation with invalid chest pain type"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        "cp": 5,  # Should be 0-4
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
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("cp" in str(error).lower() for error in errors)


def test_heart_input_negative_blood_pressure():
    """Test heart input validation with negative blood pressure"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": -50.0,  # Negative value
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
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("trestbps" in str(error).lower() for error in errors)


def test_heart_input_invalid_fbs():
    """Test heart input validation with invalid fasting blood sugar"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 2,  # Should be 0 or 1
        "restecg": 1,
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("fbs" in str(error).lower() for error in errors)


def test_heart_input_invalid_restecg():
    """Test heart input validation with invalid resting ECG"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 3,  # Should be 0-2
        "thalach": 160.0,
        "exang": 0,
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("restecg" in str(error).lower() for error in errors)


def test_heart_input_invalid_exang():
    """Test heart input validation with invalid exercise angina"""
    invalid_data = {
        "age": 50,
        "sex": 1,
        "cp": 2,
        "trestbps": 130.0,
        "chol": 220.0,
        "fbs": 0,
        "restecg": 1,
        "thalach": 160.0,
        "exang": 2,  # Should be 0 or 1
        "oldpeak": 1.5,
        "slope": 2,
        "ca": 1,
        "thal": 3
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("exang" in str(error).lower() for error in errors)


def test_heart_input_invalid_slope():
    """Test heart input validation with invalid slope"""
    invalid_data = {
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
        "slope": 4,  # Should be 0-3
        "ca": 1,
        "thal": 3
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("slope" in str(error).lower() for error in errors)


def test_heart_input_invalid_ca():
    """Test heart input validation with invalid number of major vessels"""
    invalid_data = {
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
        "ca": 5,  # Should be 0-4
        "thal": 3
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("ca" in str(error).lower() for error in errors)


def test_heart_input_invalid_thal():
    """Test heart input validation with invalid thalassemia"""
    invalid_data = {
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
        "thal": 8  # Should be 0-7
    }
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("thal" in str(error).lower() for error in errors)


# ======================
# DIABETES INPUT VALIDATION TESTS
# ======================
def test_diabetes_input_valid_data():
    """Test diabetes input validation with valid data"""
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
    
    diabetes_input = DiabetesInput(**valid_data)
    assert diabetes_input.Pregnancies == 1
    assert diabetes_input.Glucose == 130.0
    assert diabetes_input.Age == 45


def test_diabetes_input_missing_required_field():
    """Test diabetes input validation with missing required field"""
    invalid_data = {
        "Pregnancies": 1,
        "Glucose": 130.0
        # Missing other required fields
    }
    
    with pytest.raises(ValidationError) as exc_info:
        DiabetesInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert len(errors) > 0


def test_diabetes_input_negative_pregnancies():
    """Test diabetes input validation with negative pregnancies"""
    invalid_data = {
        "Pregnancies": -1,
        "Glucose": 130.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45
    }
    
    with pytest.raises(ValidationError) as exc_info:
        DiabetesInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("pregnancies" in str(error).lower() for error in errors)


def test_diabetes_input_negative_glucose():
    """Test diabetes input validation with negative glucose"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        DiabetesInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("glucose" in str(error).lower() for error in errors)


# ======================
# KIDNEY INPUT VALIDATION TESTS
# ======================
def test_kidney_input_valid_data():
    """Test kidney input validation with valid data"""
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
    
    kidney_input = KidneyInput(**valid_data)
    assert kidney_input.age == 48
    assert kidney_input.rbc == "normal"
    assert kidney_input.htn == "no"


def test_kidney_input_invalid_categorical_value():
    """Test kidney input validation with invalid categorical value"""
    invalid_data = {
        "age": 48,
        "bp": 80.0,
        "sg": 1.02,
        "al": 1.0,
        "su": 0.0,
        "rbc": "invalid_value",  # Invalid categorical value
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
    
    # Pydantic won't validate categorical values against specific options
    # But the encoder will fail during prediction
    kidney_input = KidneyInput(**invalid_data)
    assert kidney_input.rbc == "invalid_value"


def test_kidney_input_negative_age():
    """Test kidney input validation with negative age"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        KidneyInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("age" in str(error).lower() for error in errors)


# ======================
# LIVER INPUT VALIDATION TESTS
# ======================
def test_liver_input_valid_data():
    """Test liver input validation with valid data"""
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
    
    liver_input = LiverInput(**valid_data)
    assert liver_input.age == 45
    assert liver_input.gender == "Male"


def test_liver_input_negative_age():
    """Test liver input validation with negative age"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        LiverInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("age" in str(error).lower() for error in errors)


def test_liver_input_negative_bilirubin():
    """Test liver input validation with negative bilirubin"""
    invalid_data = {
        "age": 45,
        "gender": "Male",
        "total_bilirubin": -0.5,
        "direct_bilirubin": 0.2,
        "alkaline_phosphotase": 200,
        "alamine_aminotransferase": 25,
        "aspartate_aminotransferase": 30,
        "total_proteins": 6.5,
        "albumin": 3.5,
        "albumin_globulin_ratio": 1.0
    }
    
    with pytest.raises(ValidationError) as exc_info:
        LiverInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("bilirubin" in str(error).lower() for error in errors)


# ======================
# STROKE INPUT VALIDATION TESTS
# ======================
def test_stroke_input_valid_data():
    """Test stroke input validation with valid data"""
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
    
    stroke_input = StrokeInput(**valid_data)
    assert stroke_input.age == 45
    assert stroke_input.gender == "Male"
    assert stroke_input.hypertension == 1


def test_stroke_input_invalid_gender():
    """Test stroke input validation with invalid gender"""
    invalid_data = {
        "id": 12345,
        "gender": "InvalidGender",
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
    
    # Pydantic won't validate against specific enum values
    # But the encoder will fail during prediction
    stroke_input = StrokeInput(**invalid_data)
    assert stroke_input.gender == "InvalidGender"


def test_stroke_input_negative_age():
    """Test stroke input validation with negative age"""
    invalid_data = {
        "id": 12345,
        "gender": "Male",
        "age": -10,
        "hypertension": 1,
        "heart_disease": 0,
        "ever_married": "Yes",
        "work_type": "Private",
        "Residence_type": "Urban",
        "avg_glucose_level": 110.0,
        "bmi": 27.5,
        "smoking_status": "never smoked"
    }
    
    with pytest.raises(ValidationError) as exc_info:
        StrokeInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("age" in str(error).lower() for error in errors)


def test_stroke_input_invalid_hypertension():
    """Test stroke input validation with invalid hypertension value"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        StrokeInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert any("hypertension" in str(error).lower() for error in errors)


# ======================
# COMBINED PREDICTION VALIDATION TESTS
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
    
    combined_input = CombinedPredictionInput(**valid_data)
    assert combined_input.heart is not None
    assert combined_input.diabetes is not None
    assert combined_input.stroke is not None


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
        # diabetes and stroke are optional
    }
    
    combined_input = CombinedPredictionInput(**valid_data)
    assert combined_input.heart is not None
    assert combined_input.diabetes is None
    assert combined_input.stroke is None


def test_combined_prediction_empty():
    """Test combined prediction with no disease inputs"""
    valid_data = {}
    
    combined_input = CombinedPredictionInput(**valid_data)
    assert combined_input.heart is None
    assert combined_input.diabetes is None
    assert combined_input.stroke is None


def test_combined_prediction_invalid_heart_data():
    """Test combined prediction with invalid heart data"""
    invalid_data = {
        "heart": {
            "age": 50,
            "sex": 1
            # Missing required heart fields
        }
    }
    
    with pytest.raises(ValidationError) as exc_info:
        CombinedPredictionInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert len(errors) > 0


# ======================
# TYPE VALIDATION TESTS
# ======================
def test_heart_input_type_validation():
    """Test that heart input validates field types correctly"""
    valid_data = {
        "age": 50,  # int
        "sex": 1,  # int
        "cp": 2,  # int
        "trestbps": 130.0,  # float
        "chol": 220.0,  # float
        "fbs": 0,  # int
        "restecg": 1,  # int
        "thalach": 160.0,  # float
        "exang": 0,  # int
        "oldpeak": 1.5,  # float
        "slope": 2,  # int
        "ca": 1,  # int
        "thal": 3  # int
    }
    
    heart_input = HeartInput(**valid_data)
    assert isinstance(heart_input.age, int)
    assert isinstance(heart_input.trestbps, float)


def test_diabetes_input_type_validation():
    """Test that diabetes input validates field types correctly"""
    valid_data = {
        "Pregnancies": 1,  # int
        "Glucose": 130.0,  # float
        "BloodPressure": 80.0,  # float
        "SkinThickness": 20.0,  # float
        "Insulin": 85.0,  # float
        "BMI": 27.5,  # float
        "DiabetesPedigreeFunction": 0.6,  # float
        "Age": 45  # int
    }
    
    diabetes_input = DiabetesInput(**valid_data)
    assert isinstance(diabetes_input.Pregnancies, int)
    assert isinstance(diabetes_input.Glucose, float)


def test_kidney_input_type_validation():
    """Test that kidney input validates field types correctly"""
    valid_data = {
        "age": 48,  # int
        "bp": 80.0,  # float
        "sg": 1.02,  # float
        "al": 1.0,  # float
        "su": 0.0,  # float
        "rbc": "normal",  # str
        "pc": "normal",  # str
        "pcc": "notpresent",  # str
        "ba": "notpresent",  # str
        "bgr": 121.0,  # float
        "bu": 36.0,  # float
        "sc": 1.2,  # float
        "sod": 137.0,  # float
        "pot": 4.5,  # float
        "hemo": 15.4,  # float
        "pcv": "44",  # str
        "wc": "7800",  # str
        "rc": "5.2",  # str
        "htn": "no",  # str
        "dm": "no",  # str
        "cad": "no",  # str
        "appet": "good",  # str
        "pe": "no",  # str
        "ane": "no",  # str
        "classification": "notckd"  # str
    }
    
    kidney_input = KidneyInput(**valid_data)
    assert isinstance(kidney_input.age, int)
    assert isinstance(kidney_input.rbc, str)
    assert isinstance(kidney_input.bp, float)


# ======================
# BOUNDARY VALUE TESTS
# ======================
def test_heart_input_boundary_age_zero():
    """Test heart input with age = 0 (boundary value)"""
    valid_data = {
        "age": 0,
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
    
    heart_input = HeartInput(**valid_data)
    assert heart_input.age == 0


def test_heart_input_boundary_sex_values():
    """Test heart input with boundary sex values"""
    for sex_value in [0, 1]:
        valid_data = {
            "age": 50,
            "sex": sex_value,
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
        
        heart_input = HeartInput(**valid_data)
        assert heart_input.sex == sex_value


def test_diabetes_input_boundary_pregnancies_zero():
    """Test diabetes input with pregnancies = 0 (boundary value)"""
    valid_data = {
        "Pregnancies": 0,
        "Glucose": 130.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45
    }
    
    diabetes_input = DiabetesInput(**valid_data)
    assert diabetes_input.Pregnancies == 0


# ======================
# NULL VALUE TESTS
# ======================
def test_heart_input_null_values():
    """Test heart input with null values"""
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
    
    with pytest.raises(ValidationError) as exc_info:
        HeartInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert len(errors) > 0


def test_diabetes_input_null_values():
    """Test diabetes input with null values"""
    invalid_data = {
        "Pregnancies": None,
        "Glucose": 130.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45
    }
    
    with pytest.raises(ValidationError) as exc_info:
        DiabetesInput(**invalid_data)
    
    errors = exc_info.value.errors()
    assert len(errors) > 0


# ======================
# EXTRA FIELDS TESTS
# ======================
def test_heart_input_extra_fields():
    """Test that heart input ignores extra fields"""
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
        "thal": 3,
        "extra_field": "should_be_ignored"
    }
    
    heart_input = HeartInput(**valid_data)
    assert not hasattr(heart_input, "extra_field")


def test_diabetes_input_extra_fields():
    """Test that diabetes input ignores extra fields"""
    valid_data = {
        "Pregnancies": 1,
        "Glucose": 130.0,
        "BloodPressure": 80.0,
        "SkinThickness": 20.0,
        "Insulin": 85.0,
        "BMI": 27.5,
        "DiabetesPedigreeFunction": 0.6,
        "Age": 45,
        "extra_field": "should_be_ignored"
    }
    
    diabetes_input = DiabetesInput(**valid_data)
    assert not hasattr(diabetes_input, "extra_field")
