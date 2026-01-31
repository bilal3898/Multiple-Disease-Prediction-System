"""
Kidney Disease Model Training Script
-----------------------------------
- Loads preprocessed kidney dataset
- Trains Random Forest classifier
- Evaluates model performance
- Saves trained model for inference
"""

import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib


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
    X_train = pd.read_csv(os.path.join(DATA_PATH, "kidney_X_train.csv"))
    X_test = pd.read_csv(os.path.join(DATA_PATH, "kidney_X_test.csv"))
    y_train = pd.read_csv(os.path.join(DATA_PATH, "kidney_y_train.csv")).values.ravel()
    y_test = pd.read_csv(os.path.join(DATA_PATH, "kidney_y_test.csv")).values.ravel()
    return X_train, X_test, y_train, y_test


# ======================
# TRAIN MODEL
# ======================
def train_model(X_train, y_train):
    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=12,
        min_samples_split=5,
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

    print("\n📊 Model Evaluation")
    print("------------------")
    print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))


# ======================
# SAVE MODEL
# ======================
def save_model(model):
    model_file = os.path.join(MODEL_PATH, "kidney_model.pkl")
    joblib.dump(model, model_file)
    print(f"\n💾 Model saved at: {model_file}")


# ======================
# MAIN EXECUTION
# ======================
def main():
    print("🔹 Loading processed kidney data...")
    X_train, X_test, y_train, y_test = load_data()

    print("🔹 Training Random Forest model...")
    model = train_model(X_train, y_train)

    print("🔹 Evaluating model...")
    evaluate_model(model, X_test, y_test)

    print("🔹 Saving trained model...")
    save_model(model)

    print("\n✅ Kidney disease model training completed successfully!")


if __name__ == "__main__":
    main()
