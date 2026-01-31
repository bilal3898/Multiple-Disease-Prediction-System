import React, { useState, useEffect } from "react";
import { HeartPulse, Calendar, Filter, Download, Trash2, Search, AlertCircle } from "lucide-react";
import { Link } from "react-router-dom";

const History = () => {
  const [predictions, setPredictions] = useState([]);
  const [filteredPredictions, setFilteredPredictions] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [filterDisease, setFilterDisease] = useState('all');
  const [filterDate, setFilterDate] = useState('all');
  const [loading, setLoading] = useState(true);

  // Mock data - in real app, this would come from API
  useEffect(() => {
    const mockPredictions = [
      {
        id: 1,
        disease: 'Heart Disease',
        prediction: 'Negative',
        probability: 0.15,
        risk_level: 'Low',
        date: '2024-01-15',
        time: '10:30 AM',
        symptoms: 'Chest pain, shortness of breath'
      },
      {
        id: 2,
        disease: 'Diabetes',
        prediction: 'Positive',
        probability: 0.78,
        risk_level: 'High',
        date: '2024-01-14',
        time: '2:45 PM',
        symptoms: 'Increased thirst, frequent urination'
      },
      {
        id: 3,
        disease: 'Kidney Disease',
        prediction: 'Negative',
        probability: 0.22,
        risk_level: 'Low',
        date: '2024-01-13',
        time: '9:15 AM',
        symptoms: 'Swelling in legs, fatigue'
      },
      {
        id: 4,
        disease: 'Liver Disease',
        prediction: 'Negative',
        probability: 0.35,
        risk_level: 'Medium',
        date: '2024-01-12',
        time: '4:20 PM',
        symptoms: 'Abdominal pain, yellow skin'
      },
      {
        id: 5,
        disease: 'Stroke',
        prediction: 'Negative',
        probability: 0.12,
        risk_level: 'Low',
        date: '2024-01-11',
        time: '11:00 AM',
        symptoms: 'Numbness in face, vision problems'
      }
    ];

    setPredictions(mockPredictions);
    setFilteredPredictions(mockPredictions);
    setLoading(false);
  }, []);

  // Apply filters
  useEffect(() => {
    let filtered = predictions;

    // Search filter
    if (searchTerm) {
      filtered = filtered.filter(p => 
        p.disease.toLowerCase().includes(searchTerm.toLowerCase()) ||
        p.prediction.toLowerCase().includes(searchTerm.toLowerCase()) ||
        p.symptoms.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Disease filter
    if (filterDisease !== 'all') {
      filtered = filtered.filter(p => p.disease === filterDisease);
    }

    // Date filter
    if (filterDate !== 'all') {
      const today = new Date();
      const filterDateObj = new Date();
      
      if (filterDate === 'week') {
        filterDateObj.setDate(today.getDate() - 7);
      } else if (filterDate === 'month') {
        filterDateObj.setMonth(today.getMonth() - 1);
      } else if (filterDate === 'year') {
        filterDateObj.setFullYear(today.getFullYear() - 1);
      }

      filtered = filtered.filter(p => new Date(p.date) >= filterDateObj);
    }

    setFilteredPredictions(filtered);
  }, [searchTerm, filterDisease, filterDate, predictions]);

  const getRiskColor = (riskLevel) => {
    switch (riskLevel.toLowerCase()) {
      case 'high': return 'result-positive';
      case 'medium': return 'result-medium';
      case 'low': return 'result-negative';
      default: return 'result-negative';
    }
  };

  const getPredictionIcon = (disease) => {
    const icons = {
      'Heart Disease': '❤️',
      'Diabetes': '🩺',
      'Kidney Disease': '🫘',
      'Liver Disease': '🟡',
      'Stroke': '🧠'
    };
    return icons[disease] || '🏥';
  };

  const handleDelete = (id) => {
    if (window.confirm('Are you sure you want to delete this prediction record?')) {
      setPredictions(predictions.filter(p => p.id !== id));
    }
  };

  const handleExport = () => {
    // In real app, this would export to CSV/PDF
    alert('Export feature coming soon!');
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <HeartPulse className="w-16 h-16 text-purple-600 mx-auto mb-4 animate-pulse" />
          <p className="text-gray-600">Loading prediction history...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="hero-gradient py-20">
        <div className="max-w-7xl mx-auto px-6 hero-content">
          <div className="text-center">
            <h1 className="section-heading text-center fade-in">
              Prediction History
            </h1>
            <p className="sub-text text-center max-w-3xl mx-auto fade-in">
              Track your disease prediction results over time and monitor your health trends.
            </p>
          </div>
        </div>
      </section>

      {/* Filters and Search */}
      <section className="py-8">
        <div className="max-w-7xl mx-auto px-6">
          <div className="glass-card p-6">
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              {/* Search */}
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
                <input
                  type="text"
                  placeholder="Search predictions..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="input-field w-full pl-10"
                />
              </div>

              {/* Disease Filter */}
              <div>
                <select
                  value={filterDisease}
                  onChange={(e) => setFilterDisease(e.target.value)}
                  className="input-field w-full"
                >
                  <option value="all">All Diseases</option>
                  <option value="Heart Disease">Heart Disease</option>
                  <option value="Diabetes">Diabetes</option>
                  <option value="Kidney Disease">Kidney Disease</option>
                  <option value="Liver Disease">Liver Disease</option>
                  <option value="Stroke">Stroke</option>
                </select>
              </div>

              {/* Date Filter */}
              <div>
                <select
                  value={filterDate}
                  onChange={(e) => setFilterDate(e.target.value)}
                  className="input-field w-full"
                >
                  <option value="all">All Time</option>
                  <option value="week">Last Week</option>
                  <option value="month">Last Month</option>
                  <option value="year">Last Year</option>
                </select>
              </div>

              {/* Export Button */}
              <button
                onClick={handleExport}
                className="btn-secondary flex items-center justify-center gap-2"
              >
                <Download size={20} />
                Export
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Predictions List */}
      <section className="py-8">
        <div className="max-w-7xl mx-auto px-6">
          {filteredPredictions.length === 0 ? (
            <div className="glass-card p-12 text-center">
              <AlertCircle className="w-16 h-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-800 mb-2">No predictions found</h3>
              <p className="text-gray-600 mb-6">
                {searchTerm || filterDisease !== 'all' || filterDate !== 'all'
                  ? 'Try adjusting your filters or search terms.'
                  : 'Start by making your first disease prediction.'}
              </p>
              <Link to="/" className="btn-primary">
                Make a Prediction
              </Link>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredPredictions.map((prediction) => (
                <div key={prediction.id} className="disease-card">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex items-center gap-3">
                      <span className="text-2xl">{getPredictionIcon(prediction.disease)}</span>
                      <div>
                        <h3 className="font-bold text-gray-800">{prediction.disease}</h3>
                        <p className="text-sm text-gray-500">
                          {prediction.date} at {prediction.time}
                        </p>
                      </div>
                    </div>
                    <button
                      onClick={() => handleDelete(prediction.id)}
                      className="text-red-500 hover:text-red-700 transition-colors"
                    >
                      <Trash2 size={18} />
                    </button>
                  </div>

                  <div className={`p-4 rounded-lg mb-4 ${getRiskColor(prediction.risk_level)}`}>
                    <div className="flex justify-between items-center mb-2">
                      <span className="font-semibold">Result: {prediction.prediction}</span>
                      <span className="text-sm font-medium">
                        {Math.round(prediction.probability * 100)}%
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className={`h-2 rounded-full ${
                          prediction.probability > 0.7 ? 'bg-red-500' :
                          prediction.probability > 0.4 ? 'bg-yellow-500' : 'bg-green-500'
                        }`}
                        style={{ width: `${prediction.probability * 100}%` }}
                      ></div>
                    </div>
                  </div>

                  <div className="space-y-2">
                    <div className="flex justify-between text-sm">
                      <span className="text-gray-600">Risk Level:</span>
                      <span className={`font-medium ${
                        prediction.risk_level === 'High' ? 'text-red-600' :
                        prediction.risk_level === 'Medium' ? 'text-yellow-600' : 'text-green-600'
                      }`}>
                        {prediction.risk_level}
                      </span>
                    </div>
                    <div className="text-sm">
                      <span className="text-gray-600">Symptoms:</span>
                      <p className="text-gray-800 mt-1">{prediction.symptoms}</p>
                    </div>
                  </div>

                  <div className="mt-4 pt-4 border-t border-gray-200">
                    <Link
                      to={`/${prediction.disease.toLowerCase().replace(' disease', '')}`}
                      className="text-purple-600 hover:text-purple-700 text-sm font-medium"
                    >
                      Retest →
                    </Link>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Statistics Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6">
          <h2 className="section-heading text-center">Your Health Statistics</h2>
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mt-12">
            <div className="glass-card p-6 text-center">
              <div className="text-3xl font-bold text-purple-600 mb-2">
                {predictions.length}
              </div>
              <p className="text-gray-600">Total Predictions</p>
            </div>
            <div className="glass-card p-6 text-center">
              <div className="text-3xl font-bold text-green-600 mb-2">
                {predictions.filter(p => p.prediction === 'Negative').length}
              </div>
              <p className="text-gray-600">Negative Results</p>
            </div>
            <div className="glass-card p-6 text-center">
              <div className="text-3xl font-bold text-red-600 mb-2">
                {predictions.filter(p => p.prediction === 'Positive').length}
              </div>
              <p className="text-gray-600">Positive Results</p>
            </div>
            <div className="glass-card p-6 text-center">
              <div className="text-3xl font-bold text-blue-600 mb-2">
                {predictions.length > 0 ? Math.round(
                  (predictions.filter(p => p.prediction === 'Negative').length / predictions.length) * 100
                ) : 0}%
              </div>
              <p className="text-gray-600">Overall Health Score</p>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default History;
