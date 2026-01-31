import React from "react";
import { HeartPulse, Users, Shield, Award, Clock, Target } from "lucide-react";
import { Link } from "react-router-dom";

const About = () => {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="hero-gradient py-20">
        <div className="max-w-7xl mx-auto px-6 hero-content">
          <div className="text-center">
            <h1 className="section-heading text-center fade-in">
              About AI Disease Predictor
            </h1>
            <p className="sub-text text-center max-w-3xl mx-auto fade-in">
              We are revolutionizing healthcare through advanced artificial intelligence 
              and machine learning technologies, providing early disease detection 
              for better health outcomes.
            </p>
          </div>
        </div>
      </section>

      {/* Mission Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="slide-in">
              <h2 className="text-3xl font-bold text-white mb-6">Our Mission</h2>
              <p className="text-gray-100 text-lg mb-6">
                To democratize healthcare by making advanced disease prediction technology 
                accessible to everyone, enabling early detection and prevention of serious 
                health conditions.
              </p>
              <p className="text-gray-100 text-lg mb-8">
                Our AI-powered platform analyzes multiple health parameters to provide 
                accurate predictions for various diseases, helping individuals take proactive 
                steps towards better health.
              </p>
              <Link to="/predict/all" className="btn-primary">
                Try Our Predictor
              </Link>
            </div>
            <div className="flex justify-center">
              <div className="glass-card p-8">
                <Target className="w-24 h-24 text-purple-600 mx-auto mb-4" />
                <h3 className="text-2xl font-bold text-gray-800 text-center mb-4">
                  Early Detection Saves Lives
                </h3>
                <p className="text-gray-600 text-center">
                  Our AI models can detect patterns that may indicate disease risk 
                  before symptoms become apparent.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Grid */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-6">
          <h2 className="section-heading text-center">Why Choose Us</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mt-12">
            
            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <Shield className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Secure & Private</h3>
              <p className="text-gray-600">
                Your health data is encrypted and protected with industry-standard security measures.
              </p>
            </div>

            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <Clock className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Instant Results</h3>
              <p className="text-gray-600">
                Get your disease prediction results in seconds, not days or weeks.
              </p>
            </div>

            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <Users className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Expert-Validated</h3>
              <p className="text-gray-600">
                Our AI models are trained and validated by medical professionals.
              </p>
            </div>

            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <HeartPulse className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Multiple Diseases</h3>
              <p className="text-gray-600">
                Comprehensive screening for heart, diabetes, kidney, liver, and stroke risk.
              </p>
            </div>

            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <Award className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">High Accuracy</h3>
              <p className="text-gray-600">
                Our models achieve over 90% accuracy in disease prediction.
              </p>
            </div>

            <div className="disease-card text-center">
              <div className="disease-icon mx-auto">
                <Target className="w-8 h-8" />
              </div>
              <h3 className="text-xl font-bold text-gray-800 mb-3">Easy to Use</h3>
              <p className="text-gray-600">
                Simple interface designed for users of all technical backgrounds.
              </p>
            </div>

          </div>
        </div>
      </section>

      {/* Technology Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-12">
            <h2 className="section-heading text-center">Our Technology</h2>
            <p className="sub-text max-w-3xl mx-auto">
              Built on cutting-edge machine learning algorithms and trained on millions 
              of medical records to provide accurate and reliable predictions.
            </p>
          </div>
          
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div className="glass-card p-8">
              <h3 className="text-2xl font-bold text-gray-800 mb-4">Machine Learning Models</h3>
              <ul className="space-y-3 text-gray-600">
                <li>• Random Forest for heart disease prediction</li>
                <li>• Support Vector Machines for diabetes detection</li>
                <li>• Neural Networks for kidney disease screening</li>
                <li>• Gradient Boosting for liver disease analysis</li>
                <li>• Ensemble methods for stroke risk assessment</li>
              </ul>
            </div>
            
            <div className="glass-card p-8">
              <h3 className="text-2xl font-bold text-gray-800 mb-4">Data Sources</h3>
              <ul className="space-y-3 text-gray-600">
                <li>• Clinical trial data from leading hospitals</li>
                <li>• Peer-reviewed medical research papers</li>
                <li>• Public health databases</li>
                <li>• Anonymized patient records</li>
                <li>• Real-time health monitoring data</li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <div className="glass-card p-12">
            <h2 className="text-3xl font-bold text-gray-800 mb-6">
              Ready to Take Control of Your Health?
            </h2>
            <p className="text-gray-600 text-lg mb-8">
              Start your health assessment today and get personalized insights 
              about your disease risk factors.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/" className="btn-primary">
                Start Prediction
              </Link>
              <Link to="/contact" className="btn-secondary">
                Contact Us
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default About;
