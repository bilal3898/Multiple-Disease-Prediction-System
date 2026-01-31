import React from "react";
import { motion } from "framer-motion";

const DiseaseCard = ({ title, description, icon, onClick }) => {
  return (
    <motion.div
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.98 }}
      transition={{ type: "spring", stiffness: 300 }}
      onClick={onClick}
      className="cursor-pointer rounded-2xl bg-white p-6 shadow-md 
                 hover:shadow-xl transition-all duration-300 
                 border border-gray-100"
    >
      {/* Icon */}
      <div className="flex items-center justify-center w-14 h-14 
                      rounded-xl bg-blue-100 text-blue-600 mb-4">
        {icon}
      </div>

      {/* Title */}
      <h3 className="text-xl font-semibold text-gray-800 mb-2">
        {title}
      </h3>

      {/* Description */}
      <p className="text-sm text-gray-500 leading-relaxed">
        {description}
      </p>

      {/* CTA */}
      <div className="mt-4 text-sm font-medium text-blue-600">
        Predict Now →
      </div>
    </motion.div>
  );
};

export default DiseaseCard;
