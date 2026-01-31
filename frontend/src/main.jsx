import React from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter as Router } from "react-router-dom";

// Styles
import "./styles/main.css";

// Layout Components
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

// Routes
import AppRoutes from "./routes";

const App = () => {
  return (
    <Router>
      {/* Global Navbar */}
      <Navbar />

      {/* Main Content */}
      <main className="min-h-[calc(100vh-160px)]">
        <AppRoutes />
      </main>

      {/* Global Footer */}
      <Footer />
    </Router>
  );
};

// Render the app
const container = document.getElementById("root");
const root = createRoot(container);
root.render(<App />);
