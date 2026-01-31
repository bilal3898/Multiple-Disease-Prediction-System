"""
Heart Disease Dataset Preprocessing Script
------------------------------------------
- Loads raw heart disease dataset
- Cleans missing values
- Converts target to binary
- Scales features
- Saves processed dataset and scaler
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

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "heart.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed")
SCALER_PATH = os.path.join(BASE_DIR, "src", "models", "scalers")

os.makedirs(PROCESSED_DATA_PATH, exist_ok=True)
os.makedirs(SCALER_PATH, exist_ok=True)


# ======================
# COLUMN NAMES
# ======================
COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "target"
]


def load_data():
    """Load raw heart disease data"""
    df = pd.read_csv(RAW_DATA_PATH, header=None, names=COLUMNS)
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values and convert datatypes"""
    df.replace("?", np.nan, inplace=True)
    df.dropna(inplace=True)
    df = df.astype(float)
    return df


def process_target(df: pd.DataFrame) -> pd.DataFrame:
    """Convert multi-class target to binary"""
    df["target"] = df["target"].apply(lambda x: 1 if x > 0 else 0)
    return df


def split_features_target(df: pd.DataFrame):
    """Split dataframe into X and y"""
    X = df.drop("target", axis=1)
    y = df["target"]
    return X, y


def scale_features(X_train, X_test):
    """Standardize features"""
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    joblib.dump(scaler, os.path.join(SCALER_PATH, "heart_scaler.pkl"))
    return X_train_scaled, X_test_scaled


def main():
    print("🔹 Loading data...")
    df = load_data()

    print("🔹 Cleaning data...")
    df = clean_data(df)

    print("🔹 Processing target column...")
    df = process_target(df)

    print("🔹 Splitting dataset...")
    X, y = split_features_target(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print("🔹 Scaling features...")
    X_train_scaled, X_test_scaled = scale_features(X_train, X_test)

    print("🔹 Saving processed datasets...")
    pd.DataFrame(X_train_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "heart_X_train.csv"), index=False
    )
    pd.DataFrame(X_test_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "heart_X_test.csv"), index=False
    )
    y_train.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "heart_y_train.csv"), index=False
    )
    y_test.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "heart_y_test.csv"), index=False
    )

    print("✅ Heart disease preprocessing completed successfully!")


if __name__ == "__main__":
    main()
