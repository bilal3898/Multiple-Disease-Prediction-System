import React, { useState } from "react";
import { HeartPulse, Phone, Mail, MapPin, Send, Clock, MessageCircle } from "lucide-react";
import { Link } from "react-router-dom";
import { sendContactEmail } from "../services/api";

const Contact = () => {
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    subject: '',
    message: ''
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const response = await sendContactEmail(formData);
      setSuccess(response.data.message);
      setFormData({ name: '', email: '', subject: '', message: '' });
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to send message. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="hero-gradient py-20">
        <div className="max-w-7xl mx-auto px-6 hero-content">
          <div className="text-center">
            <h1 className="section-heading text-center fade-in">
              Contact Us
            </h1>
            <p className="sub-text text-center max-w-3xl mx-auto fade-in">
              Have questions about our disease prediction services? We're here to help. 
              Reach out to our team and we'll respond as soon as possible.
            </p>
          </div>
        </div>
      </section>

      {/* Contact Content */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-6">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
            
            {/* Contact Form */}
            <div className="slide-in">
              <div className="glass-card p-8">
                <h2 className="text-2xl font-bold text-gray-800 mb-6">Send us a Message</h2>
                <form onSubmit={handleSubmit} className="space-y-6">
                  <div>
                    <label className="block text-gray-700 font-medium mb-2">
                      Your Name *
                    </label>
                    <input
                      type="text"
                      name="name"
                      value={formData.name}
                      onChange={handleChange}
                      required
                      className="input-field w-full"
                      placeholder="John Doe"
                    />
                  </div>
                  
                  <div>
                    <label className="block text-gray-700 font-medium mb-2">
                      Email Address *
                    </label>
                    <input
                      type="email"
                      name="email"
                      value={formData.email}
                      onChange={handleChange}
                      required
                      className="input-field w-full"
                      placeholder="john@example.com"
                    />
                  </div>
                  
                  <div>
                    <label className="block text-gray-700 font-medium mb-2">
                      Subject *
                    </label>
                    <input
                      type="text"
                      name="subject"
                      value={formData.subject}
                      onChange={handleChange}
                      required
                      className="input-field w-full"
                      placeholder="How can we help you?"
                    />
                  </div>
                  
                  <div>
                    <label className="block text-gray-700 font-medium mb-2">
                      Message *
                    </label>
                    <textarea
                      name="message"
                      value={formData.message}
                      onChange={handleChange}
                      required
                      rows="5"
                      className="input-field w-full resize-none"
                      placeholder="Tell us more about your inquiry..."
                    ></textarea>
                  </div>
                  
                  {/* Success Message */}
                  {success && (
                    <div className="p-4 bg-green-100 border border-green-400 text-green-700 rounded-lg">
                      {success}
                    </div>
                  )}
                  
                  {/* Error Message */}
                  {error && (
                    <div className="p-4 bg-red-100 border border-red-400 text-red-700 rounded-lg">
                      {error}
                    </div>
                  )}
                  
                  <button type="submit" disabled={loading} className="btn-primary w-full flex items-center justify-center gap-2 disabled:opacity-50">
                    {loading ? (
                      <>
                        <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
                        Sending...
                      </>
                    ) : (
                      <>
                        <Send size={20} />
                        Send Message
                      </>
                    )}
                  </button>
                </form>
              </div>
            </div>

            {/* Contact Information */}
            <div className="space-y-8">
              <div className="glass-card p-8">
                <h2 className="text-2xl font-bold text-gray-800 mb-6">Get in Touch</h2>
                
                <div className="space-y-6">
                  <div className="flex items-start gap-4">
                    <div className="p-3 bg-purple-100 rounded-lg">
                      <Phone className="w-6 h-6 text-purple-600" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-800 mb-1">Phone</h3>
                      <p className="text-gray-600">+91 8392905339</p>
                      <p className="text-gray-500 text-sm">Available 24/7</p>
                    </div>
                  </div>
                  
                  <div className="flex items-start gap-4">
                    <div className="p-3 bg-purple-100 rounded-lg">
                      <Mail className="w-6 h-6 text-purple-600" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-800 mb-1">Email</h3>
                      <p className="text-gray-600">bilalpaksh607@gmail.com</p>
                      <p className="text-gray-500 text-sm">24/7 Support</p>
                    </div>
                  </div>
                  
                  <div className="flex items-start gap-4">
                    <div className="p-3 bg-purple-100 rounded-lg">
                      <MapPin className="w-6 h-6 text-purple-600" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-800 mb-1">Office</h3>
                      <p className="text-gray-600">
                        123 Medical Center Drive<br />
                        Healthcare City, HC 12345<br />
                        United States
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-start gap-4">
                    <div className="p-3 bg-purple-100 rounded-lg">
                      <Clock className="w-6 h-6 text-purple-600" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-gray-800 mb-1">Business Hours</h3>
                      <p className="text-gray-600">
                        Monday - Friday: 9:00 AM - 6:00 PM<br />
                        Saturday: 10:00 AM - 4:00 PM<br />
                        Sunday: Closed
                      </p>
                    </div>
                  </div>
                </div>
              </div>

              {/* Social Media Section */}
              <div className="glass-card p-8">
                <h3 className="text-xl font-bold text-gray-800 mb-4">Connect With Us</h3>
                
                <div className="space-y-4">
                  <a 
                    href="https://www.linkedin.com/in/bilal3898" 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="flex items-center gap-3 p-3 bg-blue-50 rounded-lg hover:bg-blue-100 transition-colors"
                  >
                    <div className="w-8 h-8 bg-blue-600 rounded-full flex items-center justify-center">
                      <span className="text-white text-sm font-bold">in</span>
                    </div>
                    <div>
                      <p className="font-medium text-gray-800">LinkedIn</p>
                      <p className="text-sm text-gray-600">linkedin.com/in/bilal3898</p>
                    </div>
                  </a>
                  
                  <a 
                    href="https://www.instagram.com/bilal_pasha" 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="flex items-center gap-3 p-3 bg-pink-50 rounded-lg hover:bg-pink-100 transition-colors"
                  >
                    <div className="w-8 h-8 bg-pink-600 rounded-full flex items-center justify-center">
                      <span className="text-white text-sm font-bold">ig</span>
                    </div>
                    <div>
                      <p className="font-medium text-gray-800">Instagram</p>
                      <p className="text-sm text-gray-600">@bilal_pasha</p>
                    </div>
                  </a>
                  
                  <a 
                    href="https://www.twitter.com/bilal__pasha" 
                    target="_blank" 
                    rel="noopener noreferrer"
                    className="flex items-center gap-3 p-3 bg-sky-50 rounded-lg hover:bg-sky-100 transition-colors"
                  >
                    <div className="w-8 h-8 bg-sky-600 rounded-full flex items-center justify-center">
                      <span className="text-white text-sm font-bold">tw</span>
                    </div>
                    <div>
                      <p className="font-medium text-gray-800">Twitter</p>
                      <p className="text-sm text-gray-600">@bilal__pasha</p>
                    </div>
                  </a>
                </div>
              </div>

              {/* FAQ Section */}
              <div className="glass-card p-8">
                <h3 className="text-xl font-bold text-gray-800 mb-4">Frequently Asked Questions</h3>
                
                <div className="space-y-4">
                  <details className="group">
                    <summary className="flex justify-between items-center cursor-pointer font-medium text-gray-800 mb-2">
                      How accurate are your predictions?
                    </summary>
                    <p className="text-gray-600 mt-2">
                      Our AI models achieve over 90% accuracy based on extensive testing with 
                      medical datasets. However, predictions should not replace professional medical advice.
                    </p>
                  </details>
                  
                  <details className="group">
                    <summary className="flex justify-between items-center cursor-pointer font-medium text-gray-800 mb-2">
                      Is my health data secure?
                    </summary>
                    <p className="text-gray-600 mt-2">
                      Yes, we use industry-standard encryption and security measures to protect 
                      your data. All information is stored securely and never shared without consent.
                    </p>
                  </details>
                  
                  <details className="group">
                    <summary className="flex justify-between items-center cursor-pointer font-medium text-gray-800 mb-2">
                      Can I use this for emergency situations?
                    </summary>
                    <p className="text-gray-600 mt-2">
                      No, our service is for informational purposes only and should not be used 
                      in emergency situations. Always seek immediate medical attention for emergencies.
                    </p>
                  </details>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Live Chat Section */}
      <section className="py-20 bg-white/10 backdrop-blur-sm">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <div className="glass-card p-8">
            <div className="flex justify-center mb-4">
              <div className="p-4 bg-purple-100 rounded-full">
                <MessageCircle className="w-8 h-8 text-purple-600" />
              </div>
            </div>
            <h2 className="text-2xl font-bold text-gray-800 mb-4">
              Need Immediate Assistance?
            </h2>
            <p className="text-gray-600 mb-6">
              Our support team is available to help you with any questions about our 
              disease prediction services.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button className="btn-primary flex items-center justify-center gap-2">
                <MessageCircle size={20} />
                Start Live Chat
              </button>
              <Link to="/history" className="btn-secondary">
                View Prediction History
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Contact;
