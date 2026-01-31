"""
Stroke Dataset Preprocessing Script
----------------------------------
- Loads raw stroke dataset
- Handles missing values
- Encodes categorical features
- Splits train/test
- Scales numerical features
- Saves processed datasets, scaler, and encoders
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib


# ======================
# PATH CONFIGURATION
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "stroke.csv.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed")
SCALER_PATH = os.path.join(BASE_DIR, "src", "models", "scalers")
ENCODER_PATH = os.path.join(BASE_DIR, "src", "models", "encoders")

os.makedirs(PROCESSED_DATA_PATH, exist_ok=True)
os.makedirs(SCALER_PATH, exist_ok=True)
os.makedirs(ENCODER_PATH, exist_ok=True)


# ======================
# LOAD DATA
# ======================
def load_data():
    df = pd.read_csv(RAW_DATA_PATH)
    return df


# ======================
# CLEAN DATA
# ======================
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    # BMI has missing values
    df["bmi"] = df["bmi"].fillna(df["bmi"].median())

    return df


# ======================
# ENCODE CATEGORICAL DATA
# ======================
def encode_categorical(df: pd.DataFrame) -> pd.DataFrame:
    encoders = {}
    cat_cols = [
        "gender",
        "ever_married",
        "work_type",
        "Residence_type",
        "smoking_status"
    ]

    for col in cat_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    joblib.dump(encoders, os.path.join(ENCODER_PATH, "stroke_encoders.pkl"))
    return df


# ======================
# SPLIT FEATURES / TARGET
# ======================
def split_features_target(df: pd.DataFrame):
    X = df.drop("stroke", axis=1)
    y = df["stroke"]
    return X, y


# ======================
# SCALE FEATURES
# ======================
def scale_features(X_train, X_test):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    joblib.dump(scaler, os.path.join(SCALER_PATH, "stroke_scaler.pkl"))
    return X_train_scaled, X_test_scaled


# ======================
# MAIN PIPELINE
# ======================
def main():
    print("🔹 Loading data...")
    df = load_data()

    print("🔹 Cleaning data...")
    df = clean_data(df)

    print("🔹 Encoding categorical features...")
    df = encode_categorical(df)

    print("🔹 Splitting dataset...")
    X, y = split_features_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y   # IMPORTANT: imbalanced dataset
    )

    print("🔹 Scaling features...")
    X_train_scaled, X_test_scaled = scale_features(X_train, X_test)

    print("🔹 Saving processed datasets...")
    pd.DataFrame(X_train_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "stroke_X_train.csv"),
        index=False
    )
    pd.DataFrame(X_test_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "stroke_X_test.csv"),
        index=False
    )
    y_train.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "stroke_y_train.csv"),
        index=False
    )
    y_test.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "stroke_y_test.csv"),
        index=False
    )

    print("✅ Stroke preprocessing completed successfully!")


if __name__ == "__main__":
    main()
