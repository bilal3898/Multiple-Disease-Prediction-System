import React, { useState } from "react";
import { predictDiabetes } from "../services/api";

import InputForm from "../components/InputForm";

// ======================
// FORM FIELD CONFIG
// ======================
const diabetesFields = [
  {
    name: "Pregnancies",
    label: "Number of Pregnancies",
    type: "number",
    placeholder: "e.g. 2",
  },
  {
    name: "Glucose",
    label: "Glucose Level",
    type: "number",
    placeholder: "e.g. 120",
  },
  {
    name: "BloodPressure",
    label: "Blood Pressure",
    type: "number",
    placeholder: "e.g. 80",
  },
  {
    name: "SkinThickness",
    label: "Skin Thickness",
    type: "number",
    placeholder: "e.g. 25",
  },
  {
    name: "Insulin",
    label: "Insulin Level",
    type: "number",
    placeholder: "e.g. 100",
  },
  {
    name: "BMI",
    label: "BMI",
    type: "number",
    placeholder: "e.g. 32.5",
  },
  {
    name: "DiabetesPedigreeFunction",
    label: "Diabetes Pedigree Function",
    type: "number",
    placeholder: "e.g. 0.45",
  },
  {
    name: "Age",
    label: "Age",
    type: "number",
    placeholder: "e.g. 45",
  },
];


// ======================
// PAGE COMPONENT
// ======================
const Diabetes = () => {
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
      const response = await predictDiabetes(formData);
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
          Diabetes Prediction
        </h1>
        <p className="text-gray-500 mt-2">
          Enter your medical details to predict diabetes risk using AI.
        </p>
      </div>

      {/* Input Form */}
      <InputForm
        fields={diabetesFields}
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
            <span className="font-medium">Disease:</span> {result.disease}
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
            ⚠️ This result is for informational purposes only and is not a medical diagnosis.
          </p>
        </div>
      )}
    </div>
  );
};

export default Diabetes;
