# 🧠 Multiple Disease Prediction System using Machine Learning

A full-stack healthcare application that predicts the risk of multiple diseases using Machine Learning models. The system provides real-time predictions through a scalable API and an interactive web interface.

---

## 🚀 Features

* 🔮 Predicts 5 major diseases:

  * Heart Disease ❤️
  * Diabetes 🩸
  * Stroke 🧠
  * Kidney Disease 🧪
  * Liver Disease 🧬

* ⚡ Real-time prediction using FastAPI

* 📊 High accuracy (up to 91.3%) using Random Forest

* 🔁 Model comparison (Random Forest vs Logistic Regression)

* 📈 Performance metrics (Accuracy, Precision, Recall, F1-score)

* 🗄 Stores prediction history (PostgreSQL)

* 🌐 User-friendly frontend (React.js)

---

## 🧩 System Architecture

The system follows a modular architecture:

User → Frontend (React) → Backend (FastAPI) → ML Models → Database (PostgreSQL)

---

## 🛠️ Tech Stack

### 🔹 Machine Learning

* Python
* Scikit-learn
* Pandas, NumPy

### 🔹 Backend

* FastAPI
* Pydantic
* SQLAlchemy

### 🔹 Frontend

* React.js
* Axios

### 🔹 Database

* PostgreSQL

---

## 📊 Datasets Used

| Disease        | Dataset        | Samples | Features |
| -------------- | -------------- | ------- | -------- |
| Heart Disease  | UCI            | 303     | 14       |
| Diabetes       | PIMA Indians   | 768     | 9        |
| Stroke         | Kaggle         | 5110    | 11       |
| Kidney Disease | Kaggle         | 400     | 25       |
| Liver Disease  | Indian Dataset | 583     | 11       |

---

## 📈 Model Performance

| Disease        | Accuracy  |
| -------------- | --------- |
| Heart Disease  | 88.5%     |
| Diabetes       | 87.2%     |
| Stroke         | 89.1%     |
| Kidney Disease | **91.3%** |
| Liver Disease  | 85.6%     |

---

## ⚙️ API Endpoints

### 🔮 Prediction APIs

```bash
POST /api/predict/heart
POST /api/predict/diabetes
POST /api/predict/stroke
POST /api/predict/kidney
POST /api/predict/liver
```

### 📜 History API

```bash
GET /api/history/{user_id}
```

---

## 📦 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/multiple-disease-prediction.git
cd multiple-disease-prediction
```

---

### 2️⃣ Backend Setup (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

---

### 3️⃣ Frontend Setup (React)

```bash
cd frontend
npm install
npm start
```

---

### 4️⃣ Database Setup

* Install PostgreSQL
* Create a database
* Update connection string in `.env`

---

## 🧠 Machine Learning Pipeline

1. Data Cleaning (missing values, outliers)
2. Feature Scaling & Encoding
3. Train-Test Split (80/20)
4. Model Training (Random Forest, Logistic Regression)
5. Evaluation (Accuracy, Precision, Recall, F1-score)
6. Deployment using FastAPI

---

## 📊 System Performance

* ⏱ Average Prediction Time: 1.2 sec
* ⚡ API Response Time (p95): 1.8 sec
* 🗄 Database Query Time: 0.3 sec
* 👥 Supports 50+ concurrent users
* 🔄 Uptime: 99.5%

---

## 🔬 Key Insights

* Random Forest outperforms Logistic Regression by ~6–7%
* Kidney disease prediction achieved highest accuracy
* Real-time ML deployment is feasible with FastAPI

---

## 📌 Future Enhancements

* 🔍 Explainable AI (SHAP, LIME)
* 🧠 Deep Learning models
* 📱 Mobile app integration
* ⌚ Wearable device integration
* ☁️ Cloud deployment (AWS/GCP)

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Bilal Pasha**
B.Tech IT | Sharda University
📧 [2023513602.bilal@ug.sharda.ac.in](mailto:2023513602.bilal@ug.sharda.ac.in)

---

## ⭐ Support

If you like this project, please ⭐ star the repository!
