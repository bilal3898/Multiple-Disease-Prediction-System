"""
Heart Disease Model Training Script
----------------------------------
- Loads preprocessed heart disease data
- Trains Random Forest Classifier
- Evaluates model performance
- Generates structured evaluation report
- Saves trained model for inference
"""

import os
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier

from src.evaluation.model_report import generate_model_report


# ======================
# PATH CONFIGURATION
# ======================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "processed")
MODEL_PATH = os.path.join(BASE_DIR, "src", "models")

os.makedirs(MODEL_PATH, exist_ok=True)


# ======================
# LOAD DATA
# ======================
def load_data():
    X_train = pd.read_csv(os.path.join(DATA_PATH, "heart_X_train.csv"))
    X_test = pd.read_csv(os.path.join(DATA_PATH, "heart_X_test.csv"))
    y_train = pd.read_csv(
        os.path.join(DATA_PATH, "heart_y_train.csv")
    ).values.ravel()
    y_test = pd.read_csv(
        os.path.join(DATA_PATH, "heart_y_test.csv")
    ).values.ravel()

    return X_train, X_test, y_train, y_test


# ======================
# TRAIN MODEL
# ======================
def train_model(X_train, y_train):
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        class_weight="balanced"
    )
    model.fit(X_train, y_train)
    return model


# ======================
# EVALUATE MODEL
# ======================
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    report = generate_model_report(
        model_name="Heart Disease",
        y_true=y_test,
        y_pred=y_pred,
        y_prob=y_prob
    )

    print("\n📊 Model Evaluation Report")
    print("--------------------------")
    for metric, value in report["metrics"].items():
        print(f"{metric}: {value}")

    return report


# ======================
# SAVE MODEL
# ======================
def save_model(model):
    model_file = os.path.join(MODEL_PATH, "heart_model.pkl")
    joblib.dump(model, model_file)
    print(f"\n💾 Model saved at: {model_file}")


# ======================
# MAIN EXECUTION
# ======================
def main():
    print("🔹 Loading processed data...")
    X_train, X_test, y_train, y_test = load_data()

    print("🔹 Training Random Forest model...")
    model = train_model(X_train, y_train)

    print("🔹 Evaluating model...")
    report = evaluate_model(model, X_test, y_test)

    print("🔹 Saving trained model...")
    save_model(model)

    print("\n✅ Heart disease model training completed successfully!")


if __name__ == "__main__":
    main()
