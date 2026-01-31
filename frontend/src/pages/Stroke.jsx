import React, { useState } from "react";
import { predictStroke } from "../services/api";

import InputForm from "../components/InputForm";

// ======================
// FORM FIELD CONFIG
// ======================
const strokeFields = [
  {
    name: "gender",
    label: "Gender",
    type: "select",
    options: ["Male", "Female", "Other"],
  },
  {
    name: "age",
    label: "Age",
    type: "number",
    placeholder: "e.g. 60",
  },
  {
    name: "hypertension",
    label: "Hypertension (1 = Yes, 0 = No)",
    type: "number",
    placeholder: "e.g. 1",
  },
  {
    name: "heart_disease",
    label: "Heart Disease (1 = Yes, 0 = No)",
    type: "number",
    placeholder: "e.g. 0",
  },
  {
    name: "ever_married",
    label: "Ever Married",
    type: "select",
    options: ["Yes", "No"],
  },
  {
    name: "work_type",
    label: "Work Type",
    type: "select",
    options: ["Private", "Self-employed", "Govt_job", "children", "Never_worked"],
  },
  {
    name: "Residence_type",
    label: "Residence Type",
    type: "select",
    options: ["Urban", "Rural"],
  },
  {
    name: "avg_glucose_level",
    label: "Average Glucose Level",
    type: "number",
    placeholder: "e.g. 140",
  },
  {
    name: "bmi",
    label: "BMI",
    type: "number",
    placeholder: "e.g. 28.5",
  },
  {
    name: "smoking_status",
    label: "Smoking Status",
    type: "select",
    options: ["formerly smoked", "never smoked", "smokes", "Unknown"],
  },
];

// ======================
// PAGE COMPONENT
// ======================
const Stroke = () => {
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

    try {
      const response = await predictStroke(formData);
      setResult(response.data);
    } catch (err) {
      setError("Something went wrong. Please try again.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-6 py-10">
      {/* Page Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800">
          Stroke Risk Prediction
        </h1>
        <p className="text-gray-500 mt-2">
          Provide medical and lifestyle details to assess stroke risk using AI.
        </p>
      </div>

      {/* Input Form */}
      <InputForm
        fields={strokeFields}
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

export default Stroke;
