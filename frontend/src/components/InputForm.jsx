import React from "react";

const InputForm = ({ fields, formData, setFormData, onSubmit, loading }) => {
  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  return (
    <form
      onSubmit={onSubmit}
      className="bg-white rounded-2xl shadow-md p-6 space-y-6"
    >
      {/* Title */}
      <h2 className="text-xl font-semibold text-gray-800">
        Enter Medical Details
      </h2>

      {/* Dynamic Fields */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {fields.map((field) => (
          <div key={field.name} className="flex flex-col">
            <label className="text-sm text-gray-600 mb-1">
              {field.label}
            </label>

            {field.type === "select" ? (
              <select
                name={field.name}
                value={formData[field.name] || ""}
                onChange={handleChange}
                className="rounded-xl border border-gray-300 px-4 py-2 
                           focus:outline-none focus:ring-2 focus:ring-blue-500"
                required
              >
                <option value="">Select</option>
                {field.options.map((opt) => (
                  <option key={opt} value={opt}>
                    {opt}
                  </option>
                ))}
              </select>
            ) : (
              <input
                type={field.type}
                name={field.name}
                placeholder={field.placeholder}
                value={formData[field.name] || ""}
                onChange={handleChange}
                className="rounded-xl border border-gray-300 px-4 py-2 
                           focus:outline-none focus:ring-2 focus:ring-blue-500"
                required
              />
            )}
          </div>
        ))}
      </div>

      {/* Submit Button */}
      <button
        type="submit"
        disabled={loading}
        className="w-full bg-blue-600 text-white py-3 rounded-xl 
                   font-medium hover:bg-blue-700 transition-all 
                   disabled:opacity-60"
      >
        {loading ? "Predicting..." : "Predict Disease"}
      </button>
    </form>
  );
};

export default InputForm;
