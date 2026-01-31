import React from "react";
import { HeartPulse, Phone, Mail, MapPin, Facebook, Twitter, Linkedin, Github } from "lucide-react";
import { Link } from "react-router-dom";

const Footer = () => {
  return (
    <footer className="footer-gradient text-white">
      <div className="max-w-7xl mx-auto px-6 py-12">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          
          {/* Company Info */}
          <div className="space-y-4">
            <div className="flex items-center gap-3">
              <div className="p-2 bg-gradient-to-r from-purple-600 to-blue-600 rounded-xl">
                <HeartPulse size={20} className="text-white" />
              </div>
              <span className="text-lg font-bold">AI Disease Predictor</span>
            </div>
            <p className="footer-text">
              Empowering healthcare with AI-driven disease prediction technology. 
              Early detection for better health outcomes.
            </p>
            <div className="flex gap-4">
              <a href="https://www.linkedin.com/in/bilal3898" target="_blank" rel="noopener noreferrer" className="footer-link p-2 rounded-lg hover:bg-white/10 transition-colors">
                <Linkedin size={18} />
              </a>
              <a href="https://www.twitter.com/bilal__pasha" target="_blank" rel="noopener noreferrer" className="footer-link p-2 rounded-lg hover:bg-white/10 transition-colors">
                <Twitter size={18} />
              </a>
              <a href="https://www.instagram.com/bilal_pasha" target="_blank" rel="noopener noreferrer" className="footer-link p-2 rounded-lg hover:bg-white/10 transition-colors">
                <Facebook size={18} />
              </a>
              <a href="https://github.com/bilal3898" target="_blank" rel="noopener noreferrer" className="footer-link p-2 rounded-lg hover:bg-white/10 transition-colors">
                <Github size={18} />
              </a>
            </div>
          </div>

          {/* Quick Links */}
          <div className="space-y-4">
            <h3 className="text-white font-semibold text-lg mb-4">Quick Links</h3>
            <ul className="space-y-2">
              <li>
                <Link to="/" className="footer-link hover:text-white transition-colors">
                  Home
                </Link>
              </li>
              <li>
                <Link to="/about" className="footer-link hover:text-white transition-colors">
                  About Us
                </Link>
              </li>
              <li>
                <Link to="/contact" className="footer-link hover:text-white transition-colors">
                  Contact
                </Link>
              </li>
              <li>
                <Link to="/history" className="footer-link hover:text-white transition-colors">
                  Prediction History
                </Link>
              </li>
            </ul>
          </div>

          {/* Services */}
          <div className="space-y-4">
            <h3 className="text-white font-semibold text-lg mb-4">Services</h3>
            <ul className="space-y-2">
              <li>
                <Link to="/heart" className="footer-link hover:text-white transition-colors">
                  Heart Disease Prediction
                </Link>
              </li>
              <li>
                <Link to="/diabetes" className="footer-link hover:text-white transition-colors">
                  Diabetes Prediction
                </Link>
              </li>
              <li>
                <Link to="/kidney" className="footer-link hover:text-white transition-colors">
                  Kidney Disease Prediction
                </Link>
              </li>
              <li>
                <Link to="/liver" className="footer-link hover:text-white transition-colors">
                  Liver Disease Prediction
                </Link>
              </li>
              <li>
                <Link to="/stroke" className="footer-link hover:text-white transition-colors">
                  Stroke Prediction
                </Link>
              </li>
            </ul>
          </div>

          {/* Contact Info */}
          <div className="space-y-4">
            <h3 className="text-white font-semibold text-lg mb-4">Contact Info</h3>
            <div className="space-y-3">
              <div className="flex items-center gap-3">
                <Phone size={18} className="text-purple-400" />
                <span className="footer-text">+91 8392905339</span>
              </div>
              <div className="flex items-center gap-3">
                <Mail size={18} className="text-purple-400" />
                <span className="footer-text">bilalpaksh607@gmail.com</span>
              </div>
              <div className="flex items-center gap-3">
                <MapPin size={18} className="text-purple-400" />
                <span className="footer-text">
                  Available Worldwide<br />
                  Remote Support
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="border-t border-gray-700 mt-8 pt-8">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <p className="footer-text text-sm">
              © 2024 AI Disease Predictor. All rights reserved.
            </p>
            <div className="flex gap-6 mt-4 md:mt-0">
              <Link to="/privacy" className="footer-link text-sm hover:text-white transition-colors">
                Privacy Policy
              </Link>
              <Link to="/terms" className="footer-link text-sm hover:text-white transition-colors">
                Terms of Service
              </Link>
              <Link to="/disclaimer" className="footer-link text-sm hover:text-white transition-colors">
                Medical Disclaimer
              </Link>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
