import React, { useState } from "react";
import { predictLiver } from "../services/api";

import InputForm from "../components/InputForm";

// ======================
// FORM FIELD CONFIG
// ======================
const liverFields = [
  {
    name: "age",
    label: "Age",
    type: "number",
    placeholder: "e.g. 45",
  },
  {
    name: "gender",
    label: "Gender",
    type: "select",
    options: ["Male", "Female"],
  },
  {
    name: "total_bilirubin",
    label: "Total Bilirubin (mg/dL)",
    type: "number",
    placeholder: "e.g. 1.2",
  },
  {
    name: "direct_bilirubin",
    label: "Direct Bilirubin (mg/dL)",
    type: "number",
    placeholder: "e.g. 0.4",
  },
  {
    name: "alkaline_phosphotase",
    label: "Alkaline Phosphotase (IU/L)",
    type: "number",
    placeholder: "e.g. 210",
  },
  {
    name: "alamine_aminotransferase",
    label: "Alanine Aminotransferase (ALT)",
    type: "number",
    placeholder: "e.g. 35",
  },
  {
    name: "aspartate_aminotransferase",
    label: "Aspartate Aminotransferase (AST)",
    type: "number",
    placeholder: "e.g. 40",
  },
  {
    name: "total_proteins",
    label: "Total Proteins (g/dL)",
    type: "number",
    placeholder: "e.g. 6.8",
  },
  {
    name: "albumin",
    label: "Albumin (g/dL)",
    type: "number",
    placeholder: "e.g. 3.5",
  },
  {
    name: "albumin_globulin_ratio",
    label: "Albumin / Globulin Ratio",
    type: "number",
    placeholder: "e.g. 1.1",
  },
];

// ======================
// PAGE COMPONENT
// ======================
const Liver = () => {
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
      const response = await predictLiver(formData);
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
          Liver Disease Prediction
        </h1>
        <p className="text-gray-500 mt-2">
          Enter liver function test values to assess liver disease risk using AI.
        </p>
      </div>

      {/* Input Form */}
      <InputForm
        fields={liverFields}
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

export default Liver;
