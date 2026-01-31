"""
Liver Disease Dataset Preprocessing Script (ILPD)
------------------------------------------------
- Loads raw liver dataset
- Handles missing values
- Encodes categorical features
- Converts target to binary
- Splits train/test
- Scales numerical features
- Saves processed datasets and scaler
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

RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "liver.csv.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed")
SCALER_PATH = os.path.join(BASE_DIR, "src", "models", "scalers")
ENCODER_PATH = os.path.join(BASE_DIR, "src", "models", "encoders")

os.makedirs(PROCESSED_DATA_PATH, exist_ok=True)
os.makedirs(SCALER_PATH, exist_ok=True)
os.makedirs(ENCODER_PATH, exist_ok=True)


# ======================
# COLUMN NAMES (ILPD)
# ======================
COLUMNS = [
    "age",
    "gender",
    "total_bilirubin",
    "direct_bilirubin",
    "alkaline_phosphotase",
    "alamine_aminotransferase",
    "aspartate_aminotransferase",
    "total_proteins",
    "albumin",
    "albumin_globulin_ratio",
    "target"
]


# ======================
# LOAD DATA
# ======================
def load_data():
    df = pd.read_csv(RAW_DATA_PATH, header=None, names=COLUMNS)
    return df


# ======================
# CLEAN DATA
# ======================
def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df.replace("?", np.nan, inplace=True)

    # Convert numeric columns
    num_cols = df.drop(columns=["gender", "target"]).columns
    df[num_cols] = df[num_cols].astype(float)

    # Fill numeric missing values with median
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    # Fill categorical missing values with mode
    df["gender"] = df["gender"].fillna(df["gender"].mode()[0])

    return df


# ======================
# ENCODE CATEGORICAL DATA
# ======================
def encode_categorical(df: pd.DataFrame) -> pd.DataFrame:
    le = LabelEncoder()
    df["gender"] = le.fit_transform(df["gender"])

    joblib.dump(le, os.path.join(ENCODER_PATH, "liver_gender_encoder.pkl"))
    return df


# ======================
# PROCESS TARGET
# ======================
def process_target(df: pd.DataFrame) -> pd.DataFrame:
    """
    ILPD target:
    1 → Liver disease
    2 → No liver disease
    Convert to binary (1 = disease, 0 = no disease)
    """
    df["target"] = df["target"].apply(lambda x: 1 if x == 1 else 0)
    return df


# ======================
# SPLIT FEATURES / TARGET
# ======================
def split_features_target(df: pd.DataFrame):
    X = df.drop("target", axis=1)
    y = df["target"]
    return X, y


# ======================
# SCALE FEATURES
# ======================
def scale_features(X_train, X_test):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    joblib.dump(scaler, os.path.join(SCALER_PATH, "liver_scaler.pkl"))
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
        os.path.join(PROCESSED_DATA_PATH, "liver_X_train.csv"), index=False
    )
    pd.DataFrame(X_test_scaled, columns=X.columns).to_csv(
        os.path.join(PROCESSED_DATA_PATH, "liver_X_test.csv"), index=False
    )
    y_train.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "liver_y_train.csv"), index=False
    )
    y_test.to_csv(
        os.path.join(PROCESSED_DATA_PATH, "liver_y_test.csv"), index=False
    )

    print("✅ Liver disease preprocessing completed successfully!")


if __name__ == "__main__":
    main()
