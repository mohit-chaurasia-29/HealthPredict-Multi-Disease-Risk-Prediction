# Multi-Disease Risk Prediction System (HealthPredict)

An end-to-end clinical decision-support and risk prediction system evaluating four chronic health conditions: **Heart Disease**, **Diabetes**, **Chronic Kidney Disease (CKD)**, and **Liver Disease**.

Aligns directly with **United Nations Sustainable Development Goal 3 (Good Health and Well-being)**.

---

## 🏗️ Project Architecture & Tech Stack

*   **Frontend UI:** React 18, Vite 5, Tailwind CSS v4, Lucide React, Recharts. Styled with an accessible, high-contrast OLED Midnight-Blue healthcare theme.
*   **Backend API:** Python 3.10+, FastAPI, Uvicorn ASGI server, Pydantic data validation schemas with alias mapping.
*   **Machine Learning:** Scikit-Learn pipelines (`ColumnTransformer`, `StandardScaler`, `SimpleImputer`, `OneHotEncoder`), Joblib model serialization.
*   **Algorithms Evaluated:** Logistic Regression, Decision Tree Classifier, K-Nearest Neighbors (KNN).

---

## 📊 Benchmark Datasets & Provenance

1.  **Heart Disease:** UCI Cleveland Dataset (303 records, 13 features). Binary target for presence/absence of angiographic heart disease.
2.  **Diabetes:** Pima Indians Diabetes Database / NIDDK (768 records, 8 features). Evaluates metabolic markers in adult females.
3.  **Chronic Kidney Disease:** UCI CKD Dataset (400 records, 24 features including 11 numerical lab tests and 13 categorical markers).
4.  **Liver Disease:** UCI Indian Liver Patient Dataset - ILPD (583 records, 10 clinical features). Evaluates bilirubin, liver enzymes, and proteins.

---

## 🧠 Model Selection & Primary Metrics

In healthcare risk prediction, **False Negatives** represent the highest clinical hazard. The training pipeline uses **Stratified 5-Fold Cross Validation** prioritizing **Recall (Sensitivity)** and **F1-Score**:

| Disease | Champion Model | Accuracy | Precision | Recall (Primary) | F1-Score |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Heart Disease** | K-Nearest Neighbors | 83.6% | 82.4% | **87.5%** | 84.8% |
| **Diabetes** | K-Nearest Neighbors | 75.3% | 72.0% | **75.0%** | 73.5% |
| **Kidney Disease (CKD)** | Logistic Regression | 97.5% | 96.2% | **98.0%** | 97.1% |
| **Liver Disease** | Logistic Regression | 74.4% | 73.2% | **94.0%** | 82.3% |

---

## 🚀 Setup & Execution Guide

### 1. Backend Server (FastAPI)
```bash
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install httpx uvicorn fastapi fpdf2
uvicorn main:app --port 8000 --host 127.0.0.1 --reload
```
*   API runs at: `http://localhost:8000`
*   Interactive Swagger Documentation: `http://localhost:8000/docs`

### 2. Frontend Application (React / Vite)
```bash
cd frontend
npm install
npm run dev
```
*   Web Interface runs at: `http://localhost:5173`

### 3. Automated API Verification
```bash
cd backend
.\venv\Scripts\Activate.ps1
python test_api.py
```

---

## ⚠️ Clinical Disclaimer & Limitations
*   **Statistical Decision Support:** This software outputs calibrated machine learning risk probabilities based on historical cohort patterns. It is **not** an FDA/CE-cleared autonomous diagnostic medical device.
*   **Demographic Specificity:** Benchmark cohorts reflect regional demographics; localized clinical validation is recommended before hospital deployment.
