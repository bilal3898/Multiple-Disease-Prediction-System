"""
File Upload Routes
------------------
API endpoints for file and image uploads.
Supports CSV, Excel files and medical report images.
"""

import os
import shutil
import pandas as pd
import re
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
import uuid

# OCR imports
try:
    import pytesseract
    from PIL import Image
    OCR_AVAILABLE = True
    
    # Configure Tesseract path for Windows
    import os
    if os.name == 'nt':  # Windows
        # Try common installation paths
        tesseract_paths = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            r"C:\Users\{}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe".format(os.getenv('USERNAME')),
        ]
        for path in tesseract_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                print(f"Tesseract configured at: {path}")
                break
        else:
            print("Warning: Tesseract executable not found. Please install Tesseract OCR engine.")
except ImportError:
    OCR_AVAILABLE = False

router = APIRouter(prefix="/upload", tags=["upload"])


# ======================
# CONFIGURATION
# ======================
UPLOAD_DIR = "uploads"
ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls", ".jpg", ".jpeg", ".png", ".pdf"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


# ======================
# HELPER FUNCTIONS
# ======================
def ensure_upload_dir():
    """Ensure upload directory exists"""
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)


def get_file_extension(filename: str) -> str:
    """Get file extension from filename"""
    return os.path.splitext(filename)[1].lower()


def is_allowed_extension(extension: str) -> bool:
    """Check if file extension is allowed"""
    return extension in ALLOWED_EXTENSIONS


def generate_unique_filename(original_filename: str) -> str:
    """Generate unique filename to prevent conflicts"""
    ext = get_file_extension(original_filename)
    unique_id = str(uuid.uuid4())
    return f"{unique_id}{ext}"


# ======================
# OCR FUNCTIONS
# ======================
def extract_text_from_image(image_path: str) -> str:
    """Extract text from image using OCR"""
    if not OCR_AVAILABLE:
        raise HTTPException(
            status_code=500,
            detail="OCR not available. Please install pytesseract and Pillow: pip install pytesseract pillow"
        )
    
    try:
        # Open image
        image = Image.open(image_path)
        
        # Convert to grayscale
        image = image.convert('L')
        
        # Increase contrast
        from PIL import ImageEnhance
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2.0)
        
        # Increase sharpness
        enhancer = ImageEnhance.Sharpness(image)
        image = enhancer.enhance(2.0)
        
        # Resize for better OCR (scale up)
        width, height = image.size
        image = image.resize((width * 2, height * 2), Image.Resampling.LANCZOS)
        
        # Try multiple OCR configurations
        configs = [
            r'--oem 3 --psm 6',  # Single uniform block
            r'--oem 3 --psm 3',  # Fully automatic page segmentation
            r'--oem 3 --psm 4',  # Single column
            r'--oem 3 --psm 1',  # Automatic with OSD
        ]
        
        best_text = ""
        best_length = 0
        
        for i, config in enumerate(configs):
            try:
                text = pytesseract.image_to_string(image, config=config)
                print(f"Config {i} (psm {config[-1]}): Extracted {len(text)} characters")
                print(f"Preview: {text[:200]}")
                
                if len(text) > best_length:
                    best_text = text
                    best_length = len(text)
            except Exception as e:
                print(f"Config {i} failed: {str(e)}")
        
        print(f"Best OCR result: {best_length} characters")
        print(f"Best text preview: {best_text[:500]}")
        
        return best_text if best_text else ""
    except Exception as e:
        print(f"OCR Error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"OCR processing failed: {str(e)}"
        )


def parse_medical_data(text: str, disease_type: str) -> dict:
    """
    Parse extracted text to identify medical data fields.
    This is a flexible parser that looks for common patterns in various formats.
    """
    data = {}
    
    # Normalize text - remove extra whitespace
    text = ' '.join(text.split())
    
    # Try table-based parsing first (for data tables)
    # Look for numeric values that could be medical data
    lines = text.split('\n')
    numeric_values = []
    
    for line in lines:
        # Extract all numbers from the line
        numbers = re.findall(r'[\d.]+', line)
        for num in numbers:
            try:
                if '.' in num:
                    numeric_values.append(float(num))
                else:
                    numeric_values.append(int(num))
            except ValueError:
                pass
    
    # If we have enough numeric values, try to map them to fields
    # This is a fallback for table formats
    if len(numeric_values) >= 5:  # Minimum threshold for table data
        if disease_type == "heart" and len(numeric_values) >= 13:
            # Heart disease has 13 fields
            heart_fields = ["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"]
            for i, field in enumerate(heart_fields):
                if i < len(numeric_values):
                    data[field] = numeric_values[i]
        elif disease_type == "diabetes" and len(numeric_values) >= 8:
            # Diabetes has 8 fields
            diabetes_fields = ["pregnancies", "glucose", "blood_pressure", "skin_thickness", "insulin", "bmi", "diabetes_pedigree_function", "age"]
            for i, field in enumerate(diabetes_fields):
                if i < len(numeric_values):
                    data[field] = numeric_values[i]
        elif disease_type == "liver" and len(numeric_values) >= 10:
            # Liver has 10 fields
            liver_fields = ["age", "total_bilirubin", "direct_bilirubin", "alkaline_phosphotase", "alamine_aminotransferase", "aspartate_aminotransferase", "total_proteins", "albumin", "albumin_globulin_ratio"]
            for i, field in enumerate(liver_fields):
                if i < len(numeric_values):
                    data[field] = numeric_values[i]
            # Try to extract gender from text
            gender_match = re.search(r'(male|female)', text, re.IGNORECASE)
            if gender_match:
                data["gender"] = "Male" if gender_match.group(1).lower() == "male" else "Female"
    
    # If table parsing didn't work or we need more data, try pattern matching
    if len(data) < 5:
        # Common field patterns for different diseases
        # Each field has multiple pattern variations to handle different formats
        if disease_type == "heart":
            patterns = {
                "age": [
                    r"age[:\s=]*(\d+)",
                    r"age\s*(\d+)",
                    r"(\d+)\s*years?\s*old",
                    r"years?\s*[:\s]*(\d+)"
                ],
                "sex": [
                    r"sex[:\s=]*(\d+)",
                    r"sex\s*(\d+)",
                    r"gender[:\s=]*(\d+)",
                    r"male[:\s=]*(1)",
                    r"female[:\s=]*(0)"
                ],
                "cp": [
                    r"cp[:\s=]*(\d+)",
                    r"chest\s*pain[:\s=]*(\d+)",
                    r"cp\s*(\d+)"
                ],
                "trestbps": [
                    r"trestbps[:\s=]*([\d.]+)",
                    r"resting\s*bp[:\s=]*([\d.]+)",
                    r"blood\s*pressure[:\s=]*([\d.]+)",
                    r"bp[:\s=]*([\d.]+)"
                ],
                "chol": [
                    r"chol[:\s=]*([\d.]+)",
                    r"cholesterol[:\s=]*([\d.]+)",
                    r"chol\s*([\d.]+)"
                ],
                "fbs": [
                    r"fbs[:\s=]*(\d+)",
                    r"fasting\s*bs[:\s=]*(\d+)",
                    r"fbs\s*(\d+)"
                ],
                "restecg": [
                    r"restecg[:\s=]*(\d+)",
                    r"resting\s*ecg[:\s=]*(\d+)",
                    r"restecg\s*(\d+)"
                ],
                "thalach": [
                    r"thalach[:\s=]*([\d.]+)",
                    r"max\s*hr[:\s=]*([\d.]+)",
                    r"thalach\s*([\d.]+)"
                ],
                "exang": [
                    r"exang[:\s=]*(\d+)",
                    r"exercise\s*angina[:\s=]*(\d+)",
                    r"exang\s*(\d+)"
                ],
                "oldpeak": [
                    r"oldpeak[:\s=]*([\d.]+)",
                    r"st\s*depression[:\s=]*([\d.]+)",
                    r"oldpeak\s*([\d.]+)"
                ],
                "slope": [
                    r"slope[:\s=]*(\d+)",
                    r"st\s*slope[:\s=]*(\d+)",
                    r"slope\s*(\d+)"
                ],
                "ca": [
                    r"ca[:\s=]*(\d+)",
                    r"vessels[:\s=]*(\d+)",
                    r"ca\s*(\d+)"
                ],
                "thal": [
                    r"thal[:\s=]*(\d+)",
                    r"thal\s*(\d+)"
                ]
            }
        elif disease_type == "diabetes":
            patterns = {
                "pregnancies": [
                    r"pregnancies[:\s=]*(\d+)",
                    r"preg[:\s=]*(\d+)",
                    r"pregnancies\s*(\d+)"
                ],
                "glucose": [
                    r"glucose[:\s=]*([\d.]+)",
                    r"blood\s*glucose[:\s=]*([\d.]+)",
                    r"glucose\s*([\d.]+)"
                ],
                "blood_pressure": [
                    r"blood\s*pressure[:\s=]*([\d.]+)",
                    r"bp[:\s=]*([\d.]+)",
                    r"blood_pressure[:\s=]*([\d.]+)"
                ],
                "skin_thickness": [
                    r"skin\s*thickness[:\s=]*([\d.]+)",
                    r"skin_thickness[:\s=]*([\d.]+)",
                    r"skin\s*(\d+)"
                ],
                "insulin": [
                    r"insulin[:\s=]*([\d.]+)",
                    r"insulin\s*([\d.]+)"
                ],
                "bmi": [
                    r"bmi[:\s=]*([\d.]+)",
                    r"bmi\s*([\d.]+)"
                ],
                "diabetes_pedigree_function": [
                    r"diabetes\s*pedigree[:\s=]*([\d.]+)",
                    r"dpf[:\s=]*([\d.]+)",
                    r"diabetes_pedigree_function[:\s=]*([\d.]+)"
                ],
                "age": [
                    r"age[:\s=]*(\d+)",
                    r"age\s*(\d+)"
                ]
            }
        elif disease_type == "kidney":
            patterns = {
                "age": [r"age[:\s=]*(\d+)", r"age\s*(\d+)"],
                "blood_pressure": [r"blood\s*pressure[:\s=]*([\d.]+)", r"bp[:\s=]*([\d.]+)", r"blood_pressure[:\s=]*([\d.]+)"],
                "specific_gravity": [r"specific\s*gravity[:\s=]*([\d.]+)", r"sg[:\s=]*([\d.]+)", r"specific_gravity[:\s=]*([\d.]+)"],
                "albumin": [r"albumin[:\s=]*([\d.]+)", r"albumin\s*([\d.]+)"],
                "sugar": [r"sugar[:\s=]*([\d.]+)", r"sugar\s*([\d.]+)"],
                "red_blood_cells": [r"red\s*blood\s*cells[:\s=]*(\d+)", r"rbc[:\s=]*(\d+)", r"red_blood_cells[:\s=]*(\d+)"],
                "pus_cell": [r"pus\s*cell[:\s=]*(\d+)", r"pc[:\s=]*(\d+)", r"pus_cell[:\s=]*(\d+)"],
                "pus_cell_clumps": [r"pus\s*cell\s*clumps[:\s=]*(\d+)", r"pcc[:\s=]*(\d+)", r"pus_cell_clumps[:\s=]*(\d+)"],
                "bacteria": [r"bacteria[:\s=]*(\d+)", r"ba[:\s=]*(\d+)", r"bacteria\s*(\d+)"],
                "blood_glucose_random": [r"blood\s*glucose[:\s=]*([\d.]+)", r"bgr[:\s=]*([\d.]+)", r"blood_glucose_random[:\s=]*([\d.]+)"],
                "blood_urea": [r"blood\s*urea[:\s=]*([\d.]+)", r"bu[:\s=]*([\d.]+)", r"blood_urea[:\s=]*([\d.]+)"],
                "serum_creatinine": [r"serum\s*creatinine[:\s=]*([\d.]+)", r"sc[:\s=]*([\d.]+)", r"serum_creatinine[:\s=]*([\d.]+)"],
                "sodium": [r"sodium[:\s=]*([\d.]+)", r"sod[:\s=]*([\d.]+)", r"sodium\s*([\d.]+)"],
                "potassium": [r"potassium[:\s=]*([\d.]+)", r"pot[:\s=]*([\d.]+)", r"potassium\s*([\d.]+)"],
                "hemoglobin": [r"hemoglobin[:\s=]*([\d.]+)", r"hemo[:\s=]*([\d.]+)", r"hemoglobin\s*([\d.]+)"],
                "packed_cell_volume": [r"packed\s*cell[:\s=]*([\d.]+)", r"pcv[:\s=]*([\d.]+)", r"packed_cell_volume[:\s=]*([\d.]+)"],
                "white_blood_cell_count": [r"white\s*blood[:\s=]*([\d.]+)", r"wc[:\s=]*([\d.]+)", r"white_blood_cell_count[:\s=]*([\d.]+)"],
                "red_blood_cell_count": [r"red\s*blood[:\s=]*([\d.]+)", r"rc[:\s=]*([\d.]+)", r"red_blood_cell_count[:\s=]*([\d.]+)"],
                "hypertension": [r"hypertension[:\s=]*(\d+)", r"htn[:\s=]*(\d+)", r"hypertension\s*(\d+)"],
                "diabetes_mellitus": [r"diabetes\s*mellitus[:\s=]*(\d+)", r"dm[:\s=]*(\d+)", r"diabetes_mellitus[:\s=]*(\d+)"],
                "coronary_artery_disease": [r"coronary[:\s=]*(\d+)", r"cad[:\s=]*(\d+)", r"coronary_artery_disease[:\s=]*(\d+)"],
                "appetite": [r"appetite[:\s=]*(\d+)", r"appetite\s*(\d+)"],
                "peda_edema": [r"edema[:\s=]*(\d+)", r"peda_edema[:\s=]*(\d+)"],
                "aanemia": [r"anemia[:\s=]*(\d+)", r"aanemia[:\s=]*(\d+)"]
            }
        elif disease_type == "liver":
            patterns = {
                "age": [r"age[:\s=]*(\d+)", r"age\s*(\d+)"],
                "gender": [
                    r"gender[:\s=]*(\w+)",
                    r"sex[:\s=]*(\w+)",
                    r"gender\s*(\w+)",
                    r"male",
                    r"female"
                ],
                "total_bilirubin": [r"total\s*bilirubin[:\s=]*([\d.]+)", r"tb[:\s=]*([\d.]+)", r"total_bilirubin[:\s=]*([\d.]+)"],
                "direct_bilirubin": [r"direct\s*bilirubin[:\s=]*([\d.]+)", r"db[:\s=]*([\d.]+)", r"direct_bilirubin[:\s=]*([\d.]+)"],
                "alkaline_phosphotase": [r"alkaline[:\s=]*([\d.]+)", r"alp[:\s=]*([\d.]+)", r"alkaline_phosphotase[:\s=]*([\d.]+)"],
                "alamine_aminotransferase": [r"alamine[:\s=]*([\d.]+)", r"sgpt[:\s=]*([\d.]+)", r"alamine_aminotransferase[:\s=]*([\d.]+)"],
                "aspartate_aminotransferase": [r"aspartate[:\s=]*([\d.]+)", r"sgot[:\s=]*([\d.]+)", r"aspartate_aminotransferase[:\s=]*([\d.]+)"],
                "total_proteins": [r"total\s*proteins[:\s=]*([\d.]+)", r"tp[:\s=]*([\d.]+)", r"total_proteins[:\s=]*([\d.]+)"],
                "albumin": [r"albumin[:\s=]*([\d.]+)", r"albumin\s*([\d.]+)"],
                "albumin_globulin_ratio": [r"albumin.*ratio[:\s=]*([\d.]+)", r"agr[:\s=]*([\d.]+)", r"albumin_globulin_ratio[:\s=]*([\d.]+)"]
            }
        elif disease_type == "stroke":
            patterns = {
                "id": [r"id[:\s=]*(\d+)", r"id\s*(\d+)"],
                "gender": [
                    r"gender[:\s=]*(\w+)",
                    r"sex[:\s=]*(\w+)",
                    r"gender\s*(\w+)",
                    r"male",
                    r"female"
                ],
                "age": [r"age[:\s=]*(\d+)", r"age\s*(\d+)"],
                "hypertension": [r"hypertension[:\s=]*(\d+)", r"htn[:\s=]*(\d+)", r"hypertension\s*(\d+)"],
                "heart_disease": [r"heart\s*disease[:\s=]*(\d+)", r"hd[:\s=]*(\d+)", r"heart_disease[:\s=]*(\d+)"],
                "ever_married": [r"married[:\s=]*(\w+)", r"ever_married[:\s=]*(\w+)", r"married\s*(\w+)"],
                "work_type": [r"work[:\s=]*(\w+)", r"work_type[:\s=]*(\w+)", r"work\s*(\w+)"],
                "residence_type": [r"residence[:\s=]*(\w+)", r"residence_type[:\s=]*(\w+)"],
                "avg_glucose_level": [r"glucose[:\s=]*([\d.]+)", r"avg_glucose[:\s=]*([\d.]+)", r"avg_glucose_level[:\s=]*([\d.]+)"],
                "bmi": [r"bmi[:\s=]*([\d.]+)", r"bmi\s*([\d.]+)"],
                "smoking_status": [r"smoking[:\s=]*(\w+)", r"smoking_status[:\s=]*(\w+)", r"smokes[:\s=]*(\w+)"]
            }
        else:
            return data
        
        # Extract values using patterns - try each pattern until one matches
        for field, pattern_list in patterns.items():
            for pattern in pattern_list:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    value = match.group(1) if match.groups() else match.group(0)
                    
                    # Handle special cases for gender
                    if field == "gender":
                        if "male" in value.lower():
                            data[field] = "Male"
                        elif "female" in value.lower():
                            data[field] = "Female"
                        else:
                            data[field] = value
                    else:
                        # Try to convert to appropriate type
                        try:
                            if "." in value:
                                data[field] = float(value)
                            else:
                                data[field] = int(value)
                        except ValueError:
                            data[field] = value
                    break  # Found a match, move to next field
    
    return data


# ======================
# FILE UPLOAD ENDPOINT
# ======================
@router.post("/file")
async def upload_file(
    file: UploadFile = File(...),
    disease_type: Optional[str] = None
):
    """
    Upload a file (CSV, Excel) for disease prediction.
    
    Args:
        file: The file to upload
        disease_type: Optional disease type (heart, diabetes, kidney, liver, stroke)
    
    Returns:
        JSON response with file info and extracted data
    """
    try:
        ensure_upload_dir()
        
        # Validate file extension
        file_extension = get_file_extension(file.filename)
        if not is_allowed_extension(file_extension):
            raise HTTPException(
                status_code=400,
                detail=f"File type not allowed. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
            )
        
        # Check file size
        file_content = await file.read()
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024)}MB"
            )
        
        # Generate unique filename
        unique_filename = generate_unique_filename(file.filename)
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save file
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)
        
        # Parse file based on extension
        if file_extension in [".csv"]:
            df = pd.read_csv(file_path)
        elif file_extension in [".xlsx", ".xls"]:
            df = pd.read_excel(file_path)
        else:
            # For images/PDFs, just return file info
            return JSONResponse({
                "status": "success",
                "message": "File uploaded successfully",
                "filename": unique_filename,
                "original_filename": file.filename,
                "file_type": file_extension,
                "file_size": len(file_content),
                "file_path": file_path,
                "data": None,
                "note": "Image/PDF files require OCR processing"
            })
        
        # Convert DataFrame to dict
        data = df.to_dict(orient="records")
        
        return JSONResponse({
            "status": "success",
            "message": "File uploaded and parsed successfully",
            "filename": unique_filename,
            "original_filename": file.filename,
            "file_type": file_extension,
            "file_size": len(file_content),
            "file_path": file_path,
            "data": data,
            "row_count": len(data),
            "column_count": len(df.columns) if not df.empty else 0,
            "columns": list(df.columns) if not df.empty else []
        })
        
    except Exception as e:
        # Clean up file if error occurred
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
        
        raise HTTPException(
            status_code=500,
            detail=f"Error processing file: {str(e)}"
        )


# ======================
# IMAGE UPLOAD ENDPOINT
# ======================
@router.post("/image")
async def upload_image(
    file: UploadFile = File(...),
    disease_type: Optional[str] = None
):
    """
    Upload an image (medical report) for OCR processing.
    
    Args:
        file: The image file to upload
        disease_type: Optional disease type for context
    
    Returns:
        JSON response with file info and OCR status
    """
    try:
        ensure_upload_dir()
        
        # Validate file extension
        file_extension = get_file_extension(file.filename)
        if file_extension not in [".jpg", ".jpeg", ".png", ".pdf"]:
            raise HTTPException(
                status_code=400,
                detail="Only image files (JPG, PNG) and PDF are allowed"
            )
        
        # Check file size
        file_content = await file.read()
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024)}MB"
            )
        
        # Generate unique filename
        unique_filename = generate_unique_filename(file.filename)
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save file
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)
        
        # Perform OCR if available and disease_type is provided
        ocr_text = None
        extracted_data = None
        
        if OCR_AVAILABLE and disease_type:
            try:
                ocr_text = extract_text_from_image(file_path)
                extracted_data = parse_medical_data(ocr_text, disease_type)
            except Exception as e:
                # OCR failed, but still return success with error info
                return JSONResponse({
                    "status": "partial_success",
                    "message": "Image uploaded but OCR processing failed",
                    "filename": unique_filename,
                    "original_filename": file.filename,
                    "file_type": file_extension,
                    "file_size": len(file_content),
                    "file_path": file_path,
                    "ocr_status": "failed",
                    "ocr_error": str(e),
                    "note": "OCR processing failed. You may need to provide data manually."
                })
        
        return JSONResponse({
            "status": "success",
            "message": "Image uploaded successfully",
            "filename": unique_filename,
            "original_filename": file.filename,
            "file_type": file_extension,
            "file_size": len(file_content),
            "file_path": file_path,
            "ocr_status": "completed" if ocr_text else "pending",
            "ocr_text": ocr_text[:500] if ocr_text else None,  # First 500 chars preview
            "extracted_data": extracted_data,
            "note": "OCR processing completed" if ocr_text else "OCR processing will be performed on the image"
        })
        
    except Exception as e:
        # Clean up file if error occurred
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
        
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image: {str(e)}"
        )


# ======================
# IMAGE PREDICTION ENDPOINT
# ======================
@router.post("/predict-image")
async def predict_from_image(
    file: UploadFile = File(...),
    disease_type: str = "heart"
):
    """
    Upload an image, perform OCR, extract data, and get prediction.
    
    Args:
        file: The image file to upload
        disease_type: Type of disease to predict (heart, diabetes, kidney, liver, stroke)
    
    Returns:
        JSON response with OCR results and prediction
    """
    try:
        # Import prediction service
        from src.api.services.prediction_service import (
            predict_heart, predict_diabetes, predict_kidney,
            predict_liver, predict_stroke
        )
        
        # Map disease type to prediction function
        prediction_functions = {
            "heart": predict_heart,
            "diabetes": predict_diabetes,
            "kidney": predict_kidney,
            "liver": predict_liver,
            "stroke": predict_stroke
        }
        
        if disease_type not in prediction_functions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid disease type. Must be one of: {', '.join(prediction_functions.keys())}"
            )
        
        ensure_upload_dir()
        
        # Validate file extension
        file_extension = get_file_extension(file.filename)
        if file_extension not in [".jpg", ".jpeg", ".png", ".pdf"]:
            raise HTTPException(
                status_code=400,
                detail="Only image files (JPG, PNG) and PDF are allowed"
            )
        
        # Check file size
        file_content = await file.read()
        if len(file_content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail=f"File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024)}MB"
            )
        
        # Generate unique filename
        unique_filename = generate_unique_filename(file.filename)
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save file
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)
        
        # Perform OCR
        if not OCR_AVAILABLE:
            return JSONResponse({
                "status": "error",
                "message": "OCR not available. Please install pytesseract and Pillow: pip install pytesseract pillow",
                "filename": unique_filename,
                "original_filename": file.filename,
                "file_type": file_extension,
                "file_size": len(file_content),
                "file_path": file_path,
                "ocr_status": "not_available",
                "prediction": None
            })
        
        try:
            # Extract text from image
            ocr_text = extract_text_from_image(file_path)
            
            # Log OCR text for debugging
            print(f"OCR Text extracted (length: {len(ocr_text)}): {ocr_text[:200]}...")
            
            # Parse medical data
            extracted_data = parse_medical_data(ocr_text, disease_type)
            
            print(f"Extracted data: {extracted_data}")
            
            # Check if we extracted enough data for prediction
            if not extracted_data or len(extracted_data) < 3:
                return JSONResponse({
                    "status": "partial_success",
                    "message": "OCR completed but could not extract sufficient medical data",
                    "filename": unique_filename,
                    "original_filename": file.filename,
                    "file_type": file_extension,
                    "file_size": len(file_content),
                    "file_path": file_path,
                    "ocr_status": "completed",
                    "ocr_text": ocr_text,  # Return full OCR text for debugging
                    "extracted_data": extracted_data,
                    "prediction": None,
                    "note": f"Extracted {len(extracted_data) if extracted_data else 0} fields. Required fields vary by disease type. Please check image quality or enter data manually."
                })
            
            # Create input object based on disease type
            if disease_type == "heart":
                from src.api.schemas.heart_schema import HeartInput
                input_data = HeartInput(**extracted_data)
            elif disease_type == "diabetes":
                from src.api.schemas.diabetes_schema import DiabetesInput
                input_data = DiabetesInput(**extracted_data)
            elif disease_type == "kidney":
                from src.api.schemas.kidney_schema import KidneyInput
                input_data = KidneyInput(**extracted_data)
            elif disease_type == "liver":
                from src.api.schemas.liver_schema import LiverInput
                input_data = LiverInput(**extracted_data)
            elif disease_type == "stroke":
                from src.api.schemas.stroke_schema import StrokeInput
                input_data = StrokeInput(**extracted_data)
            
            # Get prediction
            predict_func = prediction_functions[disease_type]
            prediction = predict_func(input_data)
            
            return JSONResponse({
                "status": "success",
                "message": "Image processed and prediction completed successfully",
                "filename": unique_filename,
                "original_filename": file.filename,
                "file_type": file_extension,
                "file_size": len(file_content),
                "file_path": file_path,
                "ocr_status": "completed",
                "ocr_text": ocr_text[:500],
                "extracted_data": extracted_data,
                "prediction": prediction,
                "disease_type": disease_type
            })
            
        except Exception as e:
            return JSONResponse({
                "status": "partial_success",
                "message": f"OCR completed but prediction failed: {str(e)}",
                "filename": unique_filename,
                "original_filename": file.filename,
                "file_type": file_extension,
                "file_size": len(file_content),
                "file_path": file_path,
                "ocr_status": "completed",
                "ocr_text": ocr_text[:500] if 'ocr_text' in locals() else None,
                "extracted_data": extracted_data if 'extracted_data' in locals() else None,
                "prediction": None,
                "error": str(e)
            })
        
    except HTTPException:
        raise
    except Exception as e:
        # Clean up file if error occurred
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
        
        raise HTTPException(
            status_code=500,
            detail=f"Error processing image for prediction: {str(e)}"
        )


# ======================
# BATCH PREDICTION ENDPOINT
# ======================
@router.post("/predict-batch")
async def predict_batch(
    file: UploadFile = File(...),
    disease_type: str = "heart"
):
    """
    Upload a file and get predictions for all rows.
    
    Args:
        file: CSV/Excel file with patient data
        disease_type: Type of disease to predict (heart, diabetes, kidney, liver, stroke)
    
    Returns:
        JSON response with predictions for all rows
    """
    try:
        # Import prediction service
        from src.api.services.prediction_service import (
            predict_heart, predict_diabetes, predict_kidney,
            predict_liver, predict_stroke
        )
        
        # Map disease type to prediction function
        prediction_functions = {
            "heart": predict_heart,
            "diabetes": predict_diabetes,
            "kidney": predict_kidney,
            "liver": predict_liver,
            "stroke": predict_stroke
        }
        
        if disease_type not in prediction_functions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid disease type. Must be one of: {', '.join(prediction_functions.keys())}"
            )
        
        # Upload and parse file
        upload_response = await upload_file(file, disease_type)
        upload_data = upload_response.body.decode('utf-8')
        import json
        upload_json = json.loads(upload_data)
        
        if upload_json["data"] is None:
            raise HTTPException(
                status_code=400,
                detail="No data found in file"
            )
        
        # Get prediction function
        predict_func = prediction_functions[disease_type]
        
        # Process each row
        results = []
        for row in upload_json["data"]:
            try:
                # Create input object based on disease type
                from pydantic import BaseModel
                
                if disease_type == "heart":
                    from src.api.schemas.heart_schema import HeartInput
                    input_data = HeartInput(**row)
                elif disease_type == "diabetes":
                    from src.api.schemas.diabetes_schema import DiabetesInput
                    input_data = DiabetesInput(**row)
                elif disease_type == "kidney":
                    from src.api.schemas.kidney_schema import KidneyInput
                    input_data = KidneyInput(**row)
                elif disease_type == "liver":
                    from src.api.schemas.liver_schema import LiverInput
                    input_data = LiverInput(**row)
                elif disease_type == "stroke":
                    from src.api.schemas.stroke_schema import StrokeInput
                    input_data = StrokeInput(**row)
                
                # Get prediction
                prediction = predict_func(input_data)
                results.append({
                    "row_data": row,
                    "prediction": prediction,
                    "status": "success"
                })
                
            except Exception as e:
                results.append({
                    "row_data": row,
                    "prediction": None,
                    "status": "error",
                    "error": str(e)
                })
        
        return JSONResponse({
            "status": "success",
            "disease_type": disease_type,
            "total_rows": len(upload_json["data"]),
            "successful_predictions": sum(1 for r in results if r["status"] == "success"),
            "failed_predictions": sum(1 for r in results if r["status"] == "error"),
            "results": results
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error in batch prediction: {str(e)}"
        )


# ======================
# DELETE FILE ENDPOINT
# ======================
@router.delete("/file/{filename}")
async def delete_file(filename: str):
    """
    Delete an uploaded file.
    
    Args:
        filename: The filename to delete
    
    Returns:
        JSON response confirming deletion
    """
    try:
        file_path = os.path.join(UPLOAD_DIR, filename)
        
        if not os.path.exists(file_path):
            raise HTTPException(
                status_code=404,
                detail="File not found"
            )
        
        os.remove(file_path)
        
        return JSONResponse({
            "status": "success",
            "message": f"File {filename} deleted successfully"
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting file: {str(e)}"
        )
