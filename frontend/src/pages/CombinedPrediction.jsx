import React, { useState } from "react";
import { predictAll } from "../services/api";

import InputForm from "../components/InputForm";

/* ======================
   FIELD CONFIGS
====================== */

// Minimal + important fields only (best UX)
const heartFields = [
  { name: "age", label: "Age", type: "number" },
  { name: "sex", label: "Sex (0 = Female, 1 = Male)", type: "number" },
  { name: "cp", label: "Chest Pain Type (0-3)", type: "number" },
  { name: "trestbps", label: "Resting Blood Pressure", type: "number" },
  { name: "chol", label: "Cholesterol", type: "number" },
  { name: "fbs", label: "Fasting Blood Sugar > 120 (0/1)", type: "number" },
  { name: "restecg", label: "Resting ECG (0-2)", type: "number" },
  { name: "thalach", label: "Max Heart Rate", type: "number" },
  { name: "exang", label: "Exercise Induced Angina (0/1)", type: "number" },
  { name: "oldpeak", label: "ST Depression", type: "number" },
  { name: "slope", label: "ST Slope (0-2)", type: "number" },
  { name: "ca", label: "Number of Major Vessels (0-3)", type: "number" },
  { name: "thal", label: "Thalassemia (0-3)", type: "number" },
];

const diabetesFields = [
  { name: "Pregnancies", label: "Pregnancies", type: "number" },
  { name: "Glucose", label: "Glucose Level", type: "number" },
  { name: "BloodPressure", label: "Blood Pressure", type: "number" },
  { name: "SkinThickness", label: "Skin Thickness", type: "number" },
  { name: "Insulin", label: "Insulin Level", type: "number" },
  { name: "BMI", label: "BMI", type: "number" },
  { name: "DiabetesPedigreeFunction", label: "Diabetes Pedigree Function", type: "number" },
  { name: "Age", label: "Age", type: "number" },
];

const strokeFields = [
  {
    name: "gender",
    label: "Gender",
    type: "select",
    options: ["Male", "Female", "Other"],
  },
  { name: "age", label: "Age", type: "number" },
  { name: "hypertension", label: "Hypertension (0/1)", type: "number" },
  { name: "heart_disease", label: "Heart Disease (0/1)", type: "number" },
  { name: "ever_married", label: "Ever Married (Yes/No)", type: "select", options: ["Yes", "No"] },
  { name: "work_type", label: "Work Type", type: "select", options: ["Private", "Self-employed", "Govt_job", "children", "Never_worked"] },
  { name: "Residence_type", label: "Residence Type", type: "select", options: ["Urban", "Rural"] },
  { name: "avg_glucose_level", label: "Avg Glucose Level", type: "number" },
  { name: "bmi", label: "BMI", type: "number" },
  { name: "smoking_status", label: "Smoking Status", type: "select", options: ["never smoked", "formerly smoked", "smokes", "Unknown"] },
  { name: "id", label: "ID", type: "number" },
];

/* ======================
   PAGE COMPONENT
====================== */

const CombinedPrediction = () => {
  const [heartData, setHeartData] = useState({});
  const [diabetesData, setDiabetesData] = useState({});
  const [strokeData, setStrokeData] = useState({});

  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const payload = {
        heart: Object.keys(heartData).length ? heartData : null,
        diabetes: Object.keys(diabetesData).length ? diabetesData : null,
        stroke: Object.keys(strokeData).length ? strokeData : null,
      };

      const response = await predictAll(payload);
      setResults(response.data.results);
    } catch (err) {
      console.error(err);
      setError("Failed to generate combined prediction.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-6 py-10">
      {/* Header */}
      <h1 className="text-3xl font-bold text-gray-800 mb-2">
        Combined Disease Prediction
      </h1>
      <p className="text-gray-500 mb-8">
        Predict risks for multiple diseases in a single assessment.
      </p>

      {/* Forms */}
      <form onSubmit={handleSubmit} className="space-y-10">
        <InputForm
          fields={heartFields}
          formData={heartData}
          setFormData={setHeartData}
          loading={loading}
          onSubmit={() => {}}
        />

        <InputForm
          fields={diabetesFields}
          formData={diabetesData}
          setFormData={setDiabetesData}
          loading={loading}
          onSubmit={() => {}}
        />

        <InputForm
          fields={strokeFields}
          formData={strokeData}
          setFormData={setStrokeData}
          loading={loading}
          onSubmit={() => {}}
        />

        <button
          type="submit"
          disabled={loading}
          className="btn-primary w-full"
        >
          {loading ? "Analyzing..." : "Predict All"}
        </button>
      </form>

      {/* Error */}
      {error && (
        <p className="text-red-600 mt-6 font-medium">{error}</p>
      )}

      {/* Results */}
      {results && (
        <div className="mt-10 grid grid-cols-1 md:grid-cols-3 gap-6 fade-in">
          {Object.entries(results).map(([key, value]) => (
            <div
              key={key}
              className={`p-6 rounded-2xl shadow-md border ${
                value.prediction === "Positive"
                  ? "result-positive"
                  : "result-negative"
              }`}
            >
              <h3 className="text-lg font-semibold capitalize mb-2">
                {key} Disease
              </h3>

              <p>
                <strong>Prediction:</strong> {value.prediction}
              </p>
              <p>
                <strong>Probability:</strong>{" "}
                {(value.probability * 100).toFixed(2)}%
              </p>
              <p>
                <strong>Risk Level:</strong> {value.risk_level}
              </p>
            </div>
          ))}
        </div>
      )}

      {/* Disclaimer */}
      <p className="text-xs text-gray-400 mt-10">
        ⚠️ This combined analysis is for informational purposes only and not a
        medical diagnosis.
      </p>
    </div>
  );
};

export default CombinedPrediction;
