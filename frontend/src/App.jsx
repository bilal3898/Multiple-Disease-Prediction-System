import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

// Layout Components
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

// Pages
import Home from "./pages/Home";
import Heart from "./pages/Heart";
import Diabetes from "./pages/Diabetes";
import Kidney from "./pages/Kidney";
import Liver from "./pages/Liver";
import Stroke from "./pages/Stroke";

const App = () => {
  return (
    <Router>
      {/* Global Navbar */}
      <Navbar />

      {/* Main Content */}
      <main className="min-h-[calc(100vh-160px)]">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/heart" element={<Heart />} />
          <Route path="/diabetes" element={<Diabetes />} />
          <Route path="/kidney" element={<Kidney />} />
          <Route path="/liver" element={<Liver />} />
          <Route path="/stroke" element={<Stroke />} />
        </Routes>
      </main>

      {/* Global Footer */}
      <Footer />
    </Router>
  );
};

export default App;
