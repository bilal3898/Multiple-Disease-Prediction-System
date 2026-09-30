import React from "react";
import { Routes, Route } from "react-router-dom";

// Pages
import Home from "./pages/Home";
import Heart from "./pages/Heart";
import Diabetes from "./pages/Diabetes";
import Kidney from "./pages/Kidney";
import Liver from "./pages/Liver";
import Stroke from "./pages/Stroke";
import CombinedPrediction from "./pages/CombinedPrediction";
import About from "./pages/About";
import Contact from "./pages/Contact";
import History from "./pages/History";
import FileUploadPage from "./pages/FileUploadPage";

const AppRoutes = () => {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/heart" element={<Heart />} />
      <Route path="/diabetes" element={<Diabetes />} />
      <Route path="/kidney" element={<Kidney />} />
      <Route path="/liver" element={<Liver />} />
      <Route path="/stroke" element={<Stroke />} />
      <Route path="/predict/all" element={<CombinedPrediction />} />
      <Route path="/upload" element={<FileUploadPage />} />
      <Route path="/about" element={<About />} />
      <Route path="/contact" element={<Contact />} />
      <Route path="/history" element={<History />} />
    </Routes>
  );
};

export default AppRoutes;
