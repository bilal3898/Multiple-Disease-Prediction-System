import React from "react";
import { useNavigate } from "react-router-dom";
import {
  HeartPulse,
  Activity,
  Droplet,
  Brain,
  Stethoscope,
  Shield,
  Clock,
  Users,
  TrendingUp,
  ArrowRight,
  CheckCircle,
  Upload,
} from "lucide-react";

const Home = () => {
  const navigate = useNavigate();

  const diseases = [
    {
      name: "Heart Disease",
      icon: HeartPulse,
      description: "Assess your cardiovascular health with our advanced AI model",
      color: "heart",
      path: "/heart",
    },
    {
      name: "Diabetes",
      icon: Droplet,
      description: "Check your risk for diabetes using comprehensive health indicators",
      color: "diabetes",
      path: "/diabetes",
    },
    {
      name: "Kidney Disease",
      icon: Activity,
      description: "Evaluate kidney function and detect potential issues early",
      color: "kidney",
      path: "/kidney",
    },
    {
      name: "Liver Disease",
      icon: Stethoscope,
      description: "Monitor liver health and identify risk factors",
      color: "liver",
      path: "/liver",
    },
    {
      name: "Stroke",
      icon: Brain,
      description: "Assess stroke risk factors and get personalized insights",
      color: "stroke",
      path: "/stroke",
    },
  ];

  const features = [
    {
      icon: Shield,
      title: "Secure & Private",
      description: "Your health data is protected with enterprise-grade security",
    },
    {
      icon: Clock,
      title: "Instant Results",
      description: "Get your predictions in seconds, not days",
    },
    {
      icon: Users,
      title: "Expert Validated",
      description: "Models trained and validated by medical professionals",
    },
    {
      icon: TrendingUp,
      title: "High Accuracy",
      description: "Over 90% accuracy across all disease predictions",
    },
  ];

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="hero-gradient py-20">
        <div className="max-w-7xl mx-auto px-6 hero-content">
          <div className="text-center fade-in">
            <h1 className="section-heading text-center">
              AI-Powered Disease <span className="text-transparent bg-clip-text bg-gradient-to-r from-yellow-400 to-orange-500">Risk Prediction</span>
            </h1>
            <p className="sub-text text-center max-w-3xl mx-auto">
              Predict the risk of major diseases like heart disease, diabetes,
              kidney, liver, and stroke using advanced machine learning models.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center mt-8">
              <button
                onClick={() => navigate("/predict/all")}
                className="btn-primary flex items-center gap-2"
              >
                Start Prediction
                <ArrowRight size={20} />
              </button>
              <button
                onClick={() => navigate("/upload")}
                className="btn-secondary flex items-center gap-2"
              >
                <Upload size={20} />
                Upload File/Image
              </button>
              <button
                onClick={() => navigate("/about")}
                className="btn-secondary"
              >
                Learn More
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-12">
            <h2 className="section-heading text-center">Why Choose Our Platform</h2>
            <p className="sub-text max-w-3xl mx-auto">
              We combine cutting-edge AI technology with medical expertise to provide 
              accurate and reliable health predictions.
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            {features.map((feature, index) => (
              <div key={index} className="disease-card text-center">
                <div className="disease-icon mx-auto mb-4 bg-gradient-to-r from-purple-600 to-blue-600 text-white">
                  <feature.icon className="w-8 h-8" />
                </div>
                <h3 className="text-xl font-bold text-gray-800 mb-3">{feature.title}</h3>
                <p className="text-gray-600">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Disease Cards Section */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-12">
            <h2 className="section-heading text-center">Choose Your Health Assessment</h2>
            <p className="sub-text max-w-3xl mx-auto">
              Select from our comprehensive range of disease prediction tests 
              designed to give you insights into your health status.
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {diseases.map((disease, index) => (
              <div key={index} className="disease-card cursor-pointer group" onClick={() => navigate(disease.path)}>
                <div className={`disease-icon ${disease.color} mx-auto group-hover:scale-110 transition-transform duration-300`}>
                  <disease.icon className="w-8 h-8" />
                </div>
                <h3 className="text-xl font-bold text-gray-800 mb-3 group-hover:text-purple-600 transition-colors">
                  {disease.name}
                </h3>
                <p className="text-gray-600 mb-4">{disease.description}</p>
                <div className="flex items-center text-purple-600 font-medium group-hover:text-purple-700 transition-colors">
                  Start Assessment
                  <ArrowRight size={16} className="ml-2 group-hover:translate-x-2 transition-transform" />
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-12">
            <h2 className="section-heading text-center">How It Works</h2>
            <p className="sub-text max-w-3xl mx-auto">
              Get your health predictions in three simple steps
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-16 h-16 bg-gradient-to-r from-purple-600 to-blue-600 rounded-full flex items-center justify-center text-white text-2xl font-bold mx-auto mb-4">
                1
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Enter Your Data</h3>
              <p className="text-gray-600">
                Fill in your health information and symptoms in our secure form
              </p>
            </div>
            
            <div className="text-center">
              <div className="w-16 h-16 bg-gradient-to-r from-purple-600 to-blue-600 rounded-full flex items-center justify-center text-white text-2xl font-bold mx-auto mb-4">
                2
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">AI Analysis</h3>
              <p className="text-gray-600">
                Our advanced AI models analyze your data using millions of medical records
              </p>
            </div>
            
            <div className="text-center">
              <div className="w-16 h-16 bg-gradient-to-r from-purple-600 to-blue-600 rounded-full flex items-center justify-center text-white text-2xl font-bold mx-auto mb-4">
                3
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Get Results</h3>
              <p className="text-gray-600">
                Receive instant predictions with risk levels and personalized recommendations
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Trust Indicators */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-6">
          <div className="glass-card p-12">
            <div className="text-center mb-12">
              <h2 className="text-3xl font-bold text-gray-800 mb-4">Trusted by Healthcare Professionals</h2>
              <p className="text-gray-600 text-lg">
                Our platform is used by thousands of patients and recommended by doctors
              </p>
            </div>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
              <div>
                <div className="text-4xl font-bold text-purple-600 mb-2">50,000+</div>
                <p className="text-gray-600">Predictions Made</p>
              </div>
              <div>
                <div className="text-4xl font-bold text-purple-600 mb-2">95%</div>
                <p className="text-gray-600">User Satisfaction</p>
              </div>
              <div>
                <div className="text-4xl font-bold text-purple-600 mb-2">500+</div>
                <p className="text-gray-600">Healthcare Partners</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <div className="glass-card p-12">
            <h2 className="text-3xl font-bold text-gray-800 mb-6">
              Take Control of Your Health Today
            </h2>
            <p className="text-gray-600 text-lg mb-8">
              Start your health assessment journey and get personalized insights 
              about your disease risk factors.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button
                onClick={() => navigate("/predict/all")}
                className="btn-primary flex items-center gap-2"
              >
                <CheckCircle size={20} />
                Start Free Assessment
              </button>
              <button
                onClick={() => navigate("/contact")}
                className="btn-secondary"
              >
                Contact Support
              </button>
            </div>
          </div>
        </div>
      </section>

      {/* Disclaimer */}
      <section className="bg-white/10 backdrop-blur-sm border-t border-white/20 py-10">
        <div className="max-w-4xl mx-auto px-6">
          <p className="text-center text-sm text-gray-200">
            ⚠️ This platform provides AI-based risk prediction for informational
            purposes only and should not be considered a medical diagnosis.
            Always consult a qualified healthcare professional.
          </p>
        </div>
      </section>
    </div>
  );
};

export default Home;
