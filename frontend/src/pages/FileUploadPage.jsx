import React, { useState } from 'react';
import { FileText, Image, Activity, Heart, Droplet, Pill, Brain } from 'lucide-react';
import FileUpload from '../components/FileUpload';
import ImageUpload from '../components/ImageUpload';

const FileUploadPage = () => {
  const [activeTab, setActiveTab] = useState('file'); // 'file' or 'image'
  const [selectedDisease, setSelectedDisease] = useState('heart');
  const [uploadResult, setUploadResult] = useState(null);
  const [batchResults, setBatchResults] = useState(null);
  const [uploadedFile, setUploadedFile] = useState(null);

  const diseases = [
    { id: 'heart', name: 'Heart Disease', icon: Heart, color: 'text-red-600' },
    { id: 'diabetes', name: 'Diabetes', icon: Activity, color: 'text-blue-600' },
    { id: 'kidney', name: 'Kidney Disease', icon: Droplet, color: 'text-purple-600' },
    { id: 'liver', name: 'Liver Disease', icon: Pill, color: 'text-orange-600' },
    { id: 'stroke', name: 'Stroke', icon: Brain, color: 'text-green-600' },
  ];

  const handleFileUpload = (data, file) => {
    setUploadResult(data);
    setUploadedFile(file);
  };

  const handleImageUpload = (data, file) => {
    setUploadResult(data);
    setUploadedFile(file);
  };

  const handleBatchPrediction = async () => {
    if (!uploadedFile) return;

    const formData = new FormData();
    formData.append('file', uploadedFile);
    formData.append('disease_type', selectedDisease);

    try {
      const response = await fetch('http://localhost:8000/api/upload/predict-batch', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        setBatchResults(data);
      } else {
        alert('Batch prediction failed: ' + data.detail);
      }
    } catch (error) {
      alert('Error during batch prediction: ' + error.message);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            File & Image Upload
          </h1>
          <p className="text-lg text-gray-600">
            Upload files or medical report images for batch disease prediction
          </p>
        </div>

        {/* Tab Selection */}
        <div className="flex justify-center mb-8">
          <div className="bg-white rounded-lg shadow-md p-1 inline-flex">
            <button
              onClick={() => setActiveTab('file')}
              className={`px-6 py-3 rounded-lg font-medium transition-colors ${
                activeTab === 'file'
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-700 hover:bg-gray-100'
              }`}
            >
              <FileText className="w-5 h-5 inline mr-2" />
              File Upload
            </button>
            <button
              onClick={() => setActiveTab('image')}
              className={`px-6 py-3 rounded-lg font-medium transition-colors ${
                activeTab === 'image'
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-700 hover:bg-gray-100'
              }`}
            >
              <Image className="w-5 h-5 inline mr-2" />
              Image Upload
            </button>
          </div>
        </div>

        {/* Disease Selection */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">
            Select Disease Type
          </h2>
          <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
            {diseases.map((disease) => {
              const Icon = disease.icon;
              return (
                <button
                  key={disease.id}
                  onClick={() => setSelectedDisease(disease.id)}
                  className={`p-4 rounded-lg border-2 transition-all ${
                    selectedDisease === disease.id
                      ? 'border-blue-600 bg-blue-50'
                      : 'border-gray-200 hover:border-blue-300'
                  }`}
                >
                  <Icon className={`w-8 h-8 mx-auto mb-2 ${disease.color}`} />
                  <p className="text-sm font-medium text-gray-700">{disease.name}</p>
                </button>
              );
            })}
          </div>
        </div>

        {/* Upload Area */}
        <div className="bg-white rounded-lg shadow-md p-6 mb-8">
          <h2 className="text-xl font-semibold text-gray-800 mb-4">
            {activeTab === 'file' ? 'Upload Data File' : 'Upload Medical Report Image'}
          </h2>
          
          {activeTab === 'file' ? (
            <FileUpload
              onFileUpload={handleFileUpload}
              diseaseType={selectedDisease}
              acceptedTypes=".csv,.xlsx,.xls"
            />
          ) : (
            <ImageUpload
              onImageUpload={handleImageUpload}
              diseaseType={selectedDisease}
              acceptedTypes="image/*,.pdf"
            />
          )}
        </div>

        {/* Upload Result */}
        {uploadResult && (
          <div className="bg-white rounded-lg shadow-md p-6 mb-8">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">
              Upload Result
            </h2>
            <div className="space-y-2">
              <p><strong>Filename:</strong> {uploadResult.filename}</p>
              <p><strong>Original Filename:</strong> {uploadResult.original_filename}</p>
              <p><strong>File Type:</strong> {uploadResult.file_type}</p>
              <p><strong>File Size:</strong> {(uploadResult.file_size / 1024).toFixed(2)} KB</p>
              {uploadResult.ocr_status && (
                <p><strong>OCR Status:</strong> {uploadResult.ocr_status}</p>
              )}
              {uploadResult.row_count && (
                <p><strong>Rows Found:</strong> {uploadResult.row_count}</p>
              )}
              {uploadResult.column_count && (
                <p><strong>Columns:</strong> {uploadResult.column_count}</p>
              )}
            </div>

            {/* Display OCR extracted data for images */}
            {activeTab === 'image' && uploadResult.extracted_data && (
              <div className="mt-4">
                <h3 className="text-lg font-semibold text-gray-800 mb-2">
                  Extracted Medical Data
                </h3>
                <div className="bg-gray-50 rounded-lg p-4">
                  {Object.keys(uploadResult.extracted_data).length > 0 ? (
                    <div className="grid grid-cols-2 gap-2">
                      {Object.entries(uploadResult.extracted_data).map(([key, value]) => (
                        <div key={key} className="text-sm">
                          <span className="font-medium text-gray-700">{key}:</span>{' '}
                          <span className="text-gray-600">{value}</span>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="text-sm text-gray-500">No data extracted</p>
                  )}
                </div>
              </div>
            )}

            {/* Display OCR text preview */}
            {activeTab === 'image' && uploadResult.ocr_text && (
              <div className="mt-4">
                <h3 className="text-lg font-semibold text-gray-800 mb-2">
                  OCR Text Preview
                </h3>
                <div className="bg-gray-50 rounded-lg p-4 max-h-96 overflow-y-auto">
                  <pre className="text-xs text-gray-600 whitespace-pre-wrap font-mono">{uploadResult.ocr_text}</pre>
                </div>
              </div>
            )}

            {/* Display prediction result for images */}
            {activeTab === 'image' && uploadResult.prediction && (
              <div className="mt-4">
                <h3 className="text-lg font-semibold text-gray-800 mb-2">
                  Prediction Result
                </h3>
                <div className="bg-green-50 rounded-lg p-4">
                  <p><strong>Prediction:</strong> {uploadResult.prediction.prediction}</p>
                  <p><strong>Probability:</strong> {(uploadResult.prediction.probability * 100).toFixed(1)}%</p>
                  <p><strong>Risk Level:</strong> {uploadResult.prediction.risk_level}</p>
                </div>
              </div>
            )}

            {/* Display error message if OCR failed */}
            {activeTab === 'image' && uploadResult.status === 'partial_success' && (
              <div className="mt-4 bg-yellow-50 rounded-lg p-4">
                <p className="text-sm text-yellow-800">
                  <strong>Warning:</strong> {uploadResult.message}
                </p>
                {uploadResult.note && (
                  <p className="text-sm text-yellow-700 mt-2">{uploadResult.note}</p>
                )}
                <div className="mt-4">
                  <button
                    onClick={() => window.location.href = `/${selectedDisease}`}
                    className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors text-sm"
                  >
                    Enter Data Manually Instead
                  </button>
                </div>
              </div>
            )}

            {activeTab === 'file' && uploadResult.data && (
              <button
                onClick={handleBatchPrediction}
                className="mt-4 px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors font-medium"
              >
                Run Batch Prediction
              </button>
            )}
          </div>
        )}

        {/* Batch Prediction Results */}
        {batchResults && (
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-800 mb-4">
              Batch Prediction Results
            </h2>
            <div className="space-y-2 mb-4">
              <p><strong>Total Rows:</strong> {batchResults.total_rows}</p>
              <p><strong>Successful:</strong> {batchResults.successful_predictions}</p>
              <p><strong>Failed:</strong> {batchResults.failed_predictions}</p>
            </div>

            <div className="overflow-x-auto">
              <table className="min-w-full text-sm">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-4 py-2 text-left font-medium text-gray-700">Row</th>
                    <th className="px-4 py-2 text-left font-medium text-gray-700">Prediction</th>
                    <th className="px-4 py-2 text-left font-medium text-gray-700">Probability</th>
                    <th className="px-4 py-2 text-left font-medium text-gray-700">Risk Level</th>
                    <th className="px-4 py-2 text-left font-medium text-gray-700">Status</th>
                  </tr>
                </thead>
                <tbody>
                  {batchResults.results?.map((result, idx) => (
                    <tr key={idx} className="border-t">
                      <td className="px-4 py-2 text-gray-600">{idx + 1}</td>
                      {result.status === 'success' ? (
                        <>
                          <td className="px-4 py-2 text-gray-600">
                            {result.prediction?.prediction}
                          </td>
                          <td className="px-4 py-2 text-gray-600">
                            {(result.prediction?.probability * 100).toFixed(1)}%
                          </td>
                          <td className="px-4 py-2 text-gray-600">
                            {result.prediction?.risk_level}
                          </td>
                          <td className="px-4 py-2">
                            <span className="px-2 py-1 bg-green-100 text-green-800 rounded-full text-xs">
                              Success
                            </span>
                          </td>
                        </>
                      ) : (
                        <>
                          <td className="px-4 py-2 text-gray-400">-</td>
                          <td className="px-4 py-2 text-gray-400">-</td>
                          <td className="px-4 py-2 text-gray-400">-</td>
                          <td className="px-4 py-2">
                            <span className="px-2 py-1 bg-red-100 text-red-800 rounded-full text-xs">
                              Error
                            </span>
                          </td>
                        </>
                      )}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Info Section */}
        <div className="mt-8 bg-blue-50 rounded-lg p-6">
          <h3 className="text-lg font-semibold text-blue-900 mb-2">
            How to Use
          </h3>
          <ul className="text-blue-800 space-y-1">
            <li>• <strong>File Upload:</strong> Upload CSV or Excel files with patient data for batch prediction</li>
            <li>• <strong>Image Upload:</strong> Upload medical report images (JPG, PNG, PDF) for OCR processing</li>
            <li>• <strong>Disease Selection:</strong> Choose the type of disease prediction you need</li>
            <li>• <strong>Batch Prediction:</strong> Process multiple patient records at once</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default FileUploadPage;
