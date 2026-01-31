"""
Diabetes Dataset Preprocessing Script (PIMA Indians)
---------------------------------------------------
- Loads raw diabetes dataset
- Handles invalid zero values
- Splits train/test
- Scales features
- Saves processed datasets and scaler
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib


# ======================
# PATH CONFIGURATION
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "diabetes.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed")
SCALER_PATH = os.path.join(BASE_DIR, "src", "models", "scalers")

os.makedirs(PROCESSED_DATA_PATH, exist_ok=True)
os.makedirs(SCALER_PATH, exist_ok=True)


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
    """
    In PIMA dataset, zero values are invalid for some columns.
    Replace them with NaN and drop rows.
    """
    invalid_zero_cols = [
        "Glucose", "BloodPressure", "SkinThickness",
        "Insulin", "BMI"
    ]

    df[invalid_zero_cols] = df[invalid_zero_cols].replace(0, np.nan)
    df.dropna(inplace=True)

    return df


# ======================
# SPLIT FEATURES / TARGET
# ======================
def split_features_target(df: pd.DataFrame):
    X = df.drop("Outcome", axis=1)
    y = df["Outcome"]
    return X, y


# ======================
# SCALE FEATURES
# ======================
def scale_features(X_train, X_test):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    joblib.dump(scaler, os.path.join(SCALER_PATH, "diabetes_scaler.pkl"))
    return X_train_scaled, X_test_scaled


# ======================
# MAIN PIPELINE
# ======================
def main():
    print("🔹 Loading data...")
    df = load_data()

    print("🔹 Cleaning data (handling zero values)...")
    df = clean_data(df)

    print("🔹 Splitting dataset...")
    X, y = split_features_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("🔹 Scaling features...")
    X_train_scaled, X_test_scaled = scale_features(X_train, X_test)

    print("🔹 Saving processed datasets...")
    pd.DataFrame(X_train_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "diabetes_X_train.csv"), index=False
    )
    pd.DataFrame(X_test_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "diabetes_X_test.csv"), index=False
    )
    y_train.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "diabetes_y_train.csv"), index=False
    )
    y_test.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "diabetes_y_test.csv"), index=False
    )

    print("✅ Diabetes preprocessing completed successfully!")


if __name__ == "__main__":
    main()
