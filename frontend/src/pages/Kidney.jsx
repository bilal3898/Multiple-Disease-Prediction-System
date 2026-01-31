import React, { useState } from "react";
import { predictKidney } from "../services/api";

import InputForm from "../components/InputForm";

// ======================
// FORM FIELD CONFIG
// ======================
const kidneyFields = [
  { name: "age", label: "Age", type: "number", placeholder: "e.g. 45" },
  { name: "bp", label: "Blood Pressure", type: "number", placeholder: "e.g. 80" },
  { name: "sg", label: "Specific Gravity", type: "number", placeholder: "e.g. 1.02" },
  { name: "al", label: "Albumin", type: "number", placeholder: "e.g. 1" },
  { name: "su", label: "Sugar", type: "number", placeholder: "e.g. 0" },

  {
    name: "rbc",
    label: "Red Blood Cells",
    type: "select",
    options: ["normal", "abnormal"],
  },
  {
    name: "pc",
    label: "Pus Cell",
    type: "select",
    options: ["normal", "abnormal"],
  },
  {
    name: "pcc",
    label: "Pus Cell Clumps",
    type: "select",
    options: ["present", "notpresent"],
  },
  {
    name: "ba",
    label: "Bacteria",
    type: "select",
    options: ["present", "notpresent"],
  },

  { name: "bgr", label: "Blood Glucose Random", type: "number", placeholder: "e.g. 120" },
  { name: "bu", label: "Blood Urea", type: "number", placeholder: "e.g. 36" },
  { name: "sc", label: "Serum Creatinine", type: "number", placeholder: "e.g. 1.2" },
  { name: "sod", label: "Sodium", type: "number", placeholder: "e.g. 140" },
  { name: "pot", label: "Potassium", type: "number", placeholder: "e.g. 4.5" },
  { name: "hemo", label: "Hemoglobin", type: "number", placeholder: "e.g. 15" },
  { name: "pcv", label: "Packed Cell Volume", type: "number", placeholder: "e.g. 45" },
  { name: "wc", label: "White Blood Cell Count", type: "number", placeholder: "e.g. 9800" },
  { name: "rc", label: "Red Blood Cell Count", type: "number", placeholder: "e.g. 5.2" },

  {
    name: "htn",
    label: "Hypertension",
    type: "select",
    options: ["yes", "no"],
  },
  {
    name: "dm",
    label: "Diabetes Mellitus",
    type: "select",
    options: ["yes", "no"],
  },
  {
    name: "cad",
    label: "Coronary Artery Disease",
    type: "select",
    options: ["yes", "no"],
  },
  {
    name: "appet",
    label: "Appetite",
    type: "select",
    options: ["good", "poor"],
  },
  {
    name: "pe",
    label: "Pedal Edema",
    type: "select",
    options: ["yes", "no"],
  },
  {
    name: "ane",
    label: "Anemia",
    type: "select",
    options: ["yes", "no"],
  },
];

// ======================
// PAGE COMPONENT
// ======================
const Kidney = () => {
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
      const response = await predictKidney(formData);
      setResult(response.data);
    } catch (err) {
      setError("Something went wrong. Please try again.");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto px-6 py-10">
      {/* Page Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800">
          Kidney Disease Prediction
        </h1>
        <p className="text-gray-500 mt-2">
          Provide clinical and laboratory details to assess kidney disease risk.
        </p>
      </div>

      {/* Input Form */}
      <InputForm
        fields={kidneyFields}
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
            ⚠️ This result is for informational purposes only and is not a medical diagnosis.
          </p>
        </div>
      )}
    </div>
  );
};

export default Kidney;
