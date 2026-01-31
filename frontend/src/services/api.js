import axios from "axios";

/**
 * Axios instance
 * Centralized API configuration
 */
const api = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
  timeout: 10000,
});

/**
 * ======================
 * DISEASE PREDICTION APIs
 * ======================
 */

export const predictHeart = (data) =>
  api.post("/api/predict/heart", data);

export const predictDiabetes = (data) =>
  api.post("/api/predict/diabetes", data);

export const predictKidney = (data) =>
  api.post("/api/predict/kidney", data);

export const predictLiver = (data) =>
  api.post("/api/predict/liver", data);

export const predictStroke = (data) =>
  api.post("/api/predict/stroke", data);

/**
 * ======================
 * COMBINED PREDICTION
 * ======================
 */

export const predictAll = (data) =>
  api.post("/api/predict/all", data);

/**
 * ======================
 * HISTORY APIs
 * ======================
 */

export const getPredictionHistory = (limit = 50) =>
  api.get(`/api/history/?limit=${limit}`);

export const getPredictionStatistics = () =>
  api.get("/api/history/statistics");

export const deletePrediction = (id) =>
  api.delete(`/api/history/${id}`);

/**
 * ======================
 * CONTACT API
 * ======================
 */

export const sendContactEmail = (contactData) =>
  api.post("/api/contact/send", contactData);

/**
 * ======================
 * HEALTH CHECK
 * ======================
 */

export const healthCheck = () =>
  api.get("/");

export default api;
