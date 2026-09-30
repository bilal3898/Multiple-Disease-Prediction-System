import React, { useState } from 'react';
import { Upload, Image as ImageIcon, X, CheckCircle, AlertCircle, ZoomIn } from 'lucide-react';

const ImageUpload = ({ onImageUpload, diseaseType, acceptedTypes = "image/*,.pdf" }) => {
  const [image, setImage] = useState(null);
  const [preview, setPreview] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState(null); // 'success', 'error', null
  const [uploadMessage, setUploadMessage] = useState('');
  const [showZoom, setShowZoom] = useState(false);

  const handleImageSelect = (event) => {
    const selectedFile = event.target.files[0];
    if (selectedFile) {
      setImage(selectedFile);
      setUploadStatus(null);
      setUploadMessage('');
      
      // Create preview
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(selectedFile);
    }
  };

  const handleUpload = async () => {
    if (!image) return;

    setUploading(true);
    setUploadStatus(null);
    setUploadMessage('');

    const formData = new FormData();
    formData.append('file', image);
    if (diseaseType) {
      formData.append('disease_type', diseaseType);
    }

    try {
      const response = await fetch('http://localhost:8000/api/upload/predict-image', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        if (data.status === 'success') {
          setUploadStatus('success');
          setUploadMessage('Image processed successfully! Prediction completed.');
          
          if (onImageUpload) {
            onImageUpload(data, image);
          }
        } else if (data.status === 'partial_success') {
          setUploadStatus('warning');
          setUploadMessage(data.message || 'OCR completed but prediction failed.');
          
          if (onImageUpload) {
            onImageUpload(data, image);
          }
        } else {
          setUploadStatus('error');
          setUploadMessage(data.message || 'Upload failed');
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

  const handleRemoveImage = () => {
    setImage(null);
    setPreview(null);
    setUploadStatus(null);
    setUploadMessage('');
    setShowZoom(false);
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
      {!image ? (
        <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-blue-500 transition-colors">
          <input
            type="file"
            id="image-upload"
            className="hidden"
            accept={acceptedTypes}
            onChange={handleImageSelect}
          />
          <label
            htmlFor="image-upload"
            className="cursor-pointer flex flex-col items-center"
          >
            <ImageIcon className="w-12 h-12 text-gray-400 mb-4" />
            <p className="text-lg font-medium text-gray-700 mb-2">
              Upload medical report image
            </p>
            <p className="text-sm text-gray-500 mb-4">
              Supported formats: JPG, PNG, PDF
            </p>
            <span className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
              Choose Image
            </span>
          </label>
        </div>
      ) : (
        <div className="border border-gray-300 rounded-lg p-4">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center space-x-3">
              <ImageIcon className="w-8 h-8 text-blue-600" />
              <div>
                <p className="font-medium text-gray-800">{image.name}</p>
                <p className="text-sm text-gray-500">{formatFileSize(image.size)}</p>
              </div>
            </div>
            <button
              onClick={handleRemoveImage}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <X className="w-5 h-5 text-gray-500" />
            </button>
          </div>

          {preview && (
            <div className="mb-4 relative">
              <div className="relative inline-block">
                <img
                  src={preview}
                  alt="Preview"
                  className="max-w-full h-auto max-h-64 rounded-lg border"
                />
                <button
                  onClick={() => setShowZoom(!showZoom)}
                  className="absolute top-2 right-2 p-2 bg-white rounded-full shadow-md hover:bg-gray-100 transition-colors"
                >
                  <ZoomIn className="w-4 h-4 text-gray-700" />
                </button>
              </div>
              
              {showZoom && (
                <div className="fixed inset-0 bg-black bg-opacity-75 flex items-center justify-center z-50 p-4">
                  <div className="relative max-w-4xl max-h-full">
                    <img
                      src={preview}
                      alt="Zoomed preview"
                      className="max-w-full max-h-full object-contain rounded-lg"
                    />
                    <button
                      onClick={() => setShowZoom(false)}
                      className="absolute top-4 right-4 p-2 bg-white rounded-full shadow-md hover:bg-gray-100 transition-colors"
                    >
                      <X className="w-6 h-6 text-gray-700" />
                    </button>
                  </div>
                </div>
              )}
            </div>
          )}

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

          <div className="mt-4 p-3 bg-blue-50 rounded-lg">
            <p className="text-sm text-blue-800">
              <strong>Note:</strong> Uploaded images will be processed using OCR to extract medical data for prediction.
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default ImageUpload;
