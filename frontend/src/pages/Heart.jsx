import React, { useState } from "react";
import { predictHeart } from "../services/api";

import InputForm from "../components/InputForm";

// ======================
// FORM FIELD CONFIG
// ======================
const heartFields = [
  {
    name: "age",
    label: "Age",
    type: "number",
    placeholder: "e.g. 55",
    required: true,
  },
  {
    name: "sex",
    label: "Sex (0 = Female, 1 = Male)",
    type: "number",
    placeholder: "0 or 1",
    required: true,
  },
  {
    name: "cp",
    label: "Chest Pain Type (0–3)",
    type: "number",
    placeholder: "0-3",
    required: true,
  },
  {
    name: "trestbps",
    label: "Resting Blood Pressure (mm Hg)",
    type: "number",
    placeholder: "e.g. 120",
    required: true,
  },
  {
    name: "chol",
    label: "Serum Cholesterol (mg/dl)",
    type: "number",
    placeholder: "e.g. 200",
    required: true,
  },
  {
    name: "fbs",
    label: "Fasting Blood Sugar > 120 mg/dl (0 = False, 1 = True)",
    type: "number",
    placeholder: "0 or 1",
    required: true,
  },
  {
    name: "restecg",
    label: "Resting ECG Results (0–2)",
    type: "number",
    placeholder: "0-2",
    required: true,
  },
  {
    name: "thalach",
    label: "Maximum Heart Rate Achieved",
    type: "number",
    placeholder: "e.g. 150",
    required: true,
  },
  {
    name: "exang",
    label: "Exercise Induced Angina (0 = No, 1 = Yes)",
    type: "number",
    placeholder: "0 or 1",
    required: true,
  },
  {
    name: "oldpeak",
    label: "ST Depression Induced by Exercise",
    type: "number",
    placeholder: "e.g. 1.5",
    required: true,
  },
  {
    name: "slope",
    label: "Peak Exercise ST Segment (0–2)",
    type: "number",
    placeholder: "0-2",
    required: true,
  },
  {
    name: "ca",
    label: "Number of Major Vessels (0–3)",
    type: "number",
    placeholder: "0-3",
    required: true,
  },
  {
    name: "thal",
    label: "Thalassemia (0–3)",
    type: "number",
    placeholder: "0-3",
    required: true,
  },
];

// ======================
// PAGE COMPONENT
// ======================
const Heart = () => {
  const [formData, setFormData] = useState({});
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  // ======================
  // SUBMIT HANDLER
  // ======================
  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    // Debug: Log form data before sending
    console.log("🫀 Frontend DEBUG: Form data being sent:", formData);
    console.log("🫀 Frontend DEBUG: Form data keys:", Object.keys(formData));
    console.log("🫀 Frontend DEBUG: Number of fields:", Object.keys(formData).length);

    // Validate all required fields are present
    const requiredFields = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'];
    const missingFields = requiredFields.filter(field => !formData[field] || formData[field] === '');
    
    if (missingFields.length > 0) {
      console.error("🫀 Frontend ERROR: Missing fields:", missingFields);
      setError(`Please fill all required fields. Missing: ${missingFields.join(', ')}`);
      setLoading(false);
      return;
    }

    try {
      const response = await predictHeart(formData);
      setResult(response.data);
      console.log("🫀 Frontend DEBUG: API response:", response.data);
    } catch (err) {
      console.error("🫀 Frontend ERROR:", err);
      console.error("🫀 Frontend ERROR response:", err.response?.data);
      setError(err.response?.data?.detail || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-6 py-10">
      {/* Page Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800">
          Heart Disease Prediction
        </h1>
        <p className="text-gray-500 mt-2">
          Enter your clinical details to predict heart disease risk using AI.
        </p>
      </div>

      {/* Input Form */}
      <InputForm
        fields={heartFields}
        formData={formData}
        setFormData={setFormData}
        onSubmit={handleSubmit}
        loading={loading}
      />

      {/* Error */}
      {error && (
        <div className="mt-6 text-red-600 text-sm font-medium">
          {error}
        </div>
      )}

      {/* Result */}
      {result && (
        <div
          className={`mt-8 p-6 rounded-2xl shadow-md border ${
            result.prediction === "Positive"
              ? "bg-red-50 border-red-200"
              : "bg-green-50 border-green-200"
          }`}
        >
          <h3 className="text-xl font-semibold mb-2 text-gray-800">
            Prediction Result
          </h3>

          <p className="text-gray-700">
            <span className="font-medium">Disease:</span>{" "}
            {result.disease}
          </p>
          <p className="text-gray-700">
            <span className="font-medium">Prediction:</span>{" "}
            {result.prediction}
          </p>
          <p className="text-gray-700">
            <span className="font-medium">Probability:</span>{" "}
            {(result.probability * 100).toFixed(2)}%
          </p>
          <p className="text-gray-700">
            <span className="font-medium">Risk Level:</span>{" "}
            {result.risk_level}
          </p>

          <p className="text-xs text-gray-400 mt-4">
            ⚠️ This result is for informational purposes only and is not a
            medical diagnosis.
          </p>
        </div>
      )}
    </div>
  );
};

export default Heart;
