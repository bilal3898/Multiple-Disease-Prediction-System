import React, { useState } from 'react';
import { Upload, FileText, X, CheckCircle, AlertCircle } from 'lucide-react';

const FileUpload = ({ onFileUpload, diseaseType, acceptedTypes = ".csv,.xlsx,.xls" }) => {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState(null); // 'success', 'error', null
  const [uploadMessage, setUploadMessage] = useState('');
  const [previewData, setPreviewData] = useState(null);

  const handleFileSelect = (event) => {
    const selectedFile = event.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      setUploadStatus(null);
      setUploadMessage('');
      setPreviewData(null);
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setUploading(true);
    setUploadStatus(null);
    setUploadMessage('');

    const formData = new FormData();
    formData.append('file', file);
    if (diseaseType) {
      formData.append('disease_type', diseaseType);
    }

    try {
      const response = await fetch('http://localhost:8000/api/upload/file', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        setUploadStatus('success');
        setUploadMessage(`File uploaded successfully! ${data.row_count} rows found.`);
        setPreviewData(data);
        
        if (onFileUpload) {
          onFileUpload(data, file);
        }
      } else {
        setUploadStatus('error');
        setUploadMessage(data.detail || 'Upload failed');
      }
    } catch (error) {
      setUploadStatus('error');
      setUploadMessage('Network error. Please try again.');
    } finally {
      setUploading(false);
    }
  };

  const handleRemoveFile = () => {
    setFile(null);
    setUploadStatus(null);
    setUploadMessage('');
    setPreviewData(null);
  };

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
  };

  return (
    <div className="w-full">
      {!file ? (
        <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-blue-500 transition-colors">
          <input
            type="file"
            id="file-upload"
            className="hidden"
            accept={acceptedTypes}
            onChange={handleFileSelect}
          />
          <label
            htmlFor="file-upload"
            className="cursor-pointer flex flex-col items-center"
          >
            <Upload className="w-12 h-12 text-gray-400 mb-4" />
            <p className="text-lg font-medium text-gray-700 mb-2">
              Upload your file
            </p>
            <p className="text-sm text-gray-500 mb-4">
              Supported formats: CSV, Excel (.xlsx, .xls)
            </p>
            <span className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
              Choose File
            </span>
          </label>
        </div>
      ) : (
        <div className="border border-gray-300 rounded-lg p-4">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center space-x-3">
              <FileText className="w-8 h-8 text-blue-600" />
              <div>
                <p className="font-medium text-gray-800">{file.name}</p>
                <p className="text-sm text-gray-500">{formatFileSize(file.size)}</p>
              </div>
            </div>
            <button
              onClick={handleRemoveFile}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <X className="w-5 h-5 text-gray-500" />
            </button>
          </div>

          {uploadStatus && (
            <div className={`flex items-center space-x-2 mb-4 ${
              uploadStatus === 'success' ? 'text-green-600' : 'text-red-600'
            }`}>
              {uploadStatus === 'success' ? (
                <CheckCircle className="w-5 h-5" />
              ) : (
                <AlertCircle className="w-5 h-5" />
              )}
              <span className="text-sm">{uploadMessage}</span>
            </div>
          )}

          <button
            onClick={handleUpload}
            disabled={uploading}
            className={`w-full py-2 px-4 rounded-lg font-medium transition-colors ${
              uploading
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-blue-600 hover:bg-blue-700 text-white'
            }`}
          >
            {uploading ? 'Uploading...' : 'Upload & Process'}
          </button>

          {previewData && previewData.data && (
            <div className="mt-4">
              <p className="text-sm font-medium text-gray-700 mb-2">
                Data Preview (First 5 rows):
              </p>
              <div className="overflow-x-auto">
                <table className="min-w-full text-sm">
                  <thead className="bg-gray-50">
                    <tr>
                      {previewData.columns?.slice(0, 5).map((col, idx) => (
                        <th key={idx} className="px-3 py-2 text-left font-medium text-gray-700">
                          {col}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {previewData.data?.slice(0, 5).map((row, idx) => (
                      <tr key={idx} className="border-t">
                        {previewData.columns?.slice(0, 5).map((col, colIdx) => (
                          <td key={colIdx} className="px-3 py-2 text-gray-600">
                            {row[col]}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              {previewData.row_count > 5 && (
                <p className="text-xs text-gray-500 mt-2">
                  ... and {previewData.row_count - 5} more rows
                </p>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default FileUpload;
