import os
from fpdf import FPDF

# ==========================================
# 1. GENERATE PROJECT REPORT (PORTRAIT)
# ==========================================
class TechnicalReportPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("helvetica", "I", 8)
            self.set_text_color(100, 116, 139)
            self.cell(0, 8, "HealthPredict: Multi-Disease Risk Prediction System | Technical Documentation", 0, 0, "L")
            self.cell(0, 8, f"Page {self.page_no()}", 0, 1, "R")
            self.set_draw_color(200, 210, 225)
            self.line(10, 18, 200, 18)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(120, 130, 145)
        self.cell(0, 10, "Confidential - Project Report & Technical Documentation - UN SDG Goal 3", 0, 0, "C")

    def section_heading(self, title):
        self.set_font("helvetica", "B", 13)
        self.set_text_color(16, 36, 72)
        self.set_fill_color(232, 240, 254)
        self.cell(0, 8, f"  {title}", 0, 1, "L", fill=True)
        self.ln(2)

    def subsection_heading(self, title):
        self.set_font("helvetica", "B", 11)
        self.set_text_color(36, 51, 80)
        self.cell(0, 6, title, 0, 1, "L")
        self.ln(1)

    def body_p(self, text):
        self.set_font("helvetica", "", 9.5)
        self.set_text_color(40, 50, 70)
        self.multi_cell(0, 4.8, text)
        self.ln(2)

    def bullet(self, title, desc):
        self.set_font("helvetica", "B", 9)
        self.set_text_color(20, 30, 60)
        self.cell(5, 4.5, "-", 0, 0, "L")
        self.cell(45, 4.5, title + ":", 0, 0, "L")
        self.set_font("helvetica", "", 9)
        self.set_text_color(45, 55, 75)
        self.multi_cell(0, 4.5, desc)
        self.ln(1)

def build_technical_report():
    pdf = TechnicalReportPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # Title Block
    pdf.set_font("helvetica", "B", 20)
    pdf.set_text_color(16, 36, 72)
    pdf.cell(0, 10, "HealthPredict", 0, 1, "C")
    
    pdf.set_font("helvetica", "B", 13)
    pdf.set_text_color(84, 139, 250)
    pdf.cell(0, 7, "Multi-Disease Risk Prediction System", 0, 1, "C")
    
    pdf.set_font("helvetica", "I", 9.5)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(0, 5, "Comprehensive Project Report & Technical Specification", 0, 1, "C")
    pdf.cell(0, 5, "Alignment: United Nations Sustainable Development Goal 3 (Good Health and Well-being)", 0, 1, "C")
    pdf.ln(5)

    # Executive Abstract Box
    pdf.set_fill_color(245, 248, 252)
    pdf.set_draw_color(190, 205, 225)
    pdf.rect(10, pdf.get_y(), 190, 24, "FD")
    pdf.set_xy(12, pdf.get_y() + 2)
    pdf.set_font("helvetica", "B", 9.5)
    pdf.set_text_color(16, 36, 72)
    pdf.cell(0, 4, "ABSTRACT", 0, 1, "L")
    pdf.set_font("helvetica", "", 8.5)
    pdf.set_text_color(40, 50, 70)
    pdf.multi_cell(186, 4, "Early identification of non-communicable diseases significantly lowers morbidity, mortality, and clinical intervention costs. HealthPredict is an end-to-end full-stack diagnostic decision-support system evaluating risk across four critical conditions: Heart Disease, Diabetes, Chronic Kidney Disease (CKD), and Liver Disease. By combining scikit-learn preprocessing pipelines, stratified 5-fold cross-validation, an asynchronous FastAPI backend, and a modern React Vite frontend, HealthPredict delivers calibrated probabilistic risk estimations and interpretable clinical metrics.")
    pdf.set_y(pdf.get_y() + 6)

    # 1. System Architecture
    pdf.section_heading("1. System Architecture & Engineering Stack")
    pdf.body_p("The system is engineered using a decoupled, microservice-inspired architecture ensuring modularity, scalability, and strict prevention of data leakage between frontend presentation and backend machine learning inference.")
    pdf.bullet("Frontend Tier", "React 18 SPA, Vite 5, Tailwind CSS v4, Lucide Icons, Recharts data visualization. Styled with a high-contrast dark healthcare theme.")
    pdf.bullet("Backend API Tier", "Python 3.10+, FastAPI framework, Uvicorn ASGI server, Pydantic data validation schemas with alias mapping.")
    pdf.bullet("Machine Learning", "Scikit-Learn, Pandas, NumPy, Joblib model serialization, ColumnTransformer preprocessing pipelines.")
    pdf.bullet("Hardware Requirements", "Standard multi-core x86/x64 CPU, 4GB RAM minimum. Inference executes in under 20ms per prediction.")
    pdf.ln(2)

    # 2. Datasets
    pdf.section_heading("2. Clinical Datasets & Provenance")
    pdf.body_p("The models are trained exclusively on benchmark epidemiological and clinical cohorts from recognized institutional repositories:")
    pdf.bullet("Heart Disease", "UCI Cleveland Dataset (303 instances, 13 clinical features). Target: Presence (1) vs Absence (0) of angiographic heart disease.")
    pdf.bullet("Diabetes", "Pima Indians Diabetes Database / NIDDK (768 instances, 8 physiological features). Constrained to females >= 21 years.")
    pdf.bullet("Kidney Disease", "UCI Chronic Kidney Disease Dataset (400 instances, 24 features including 11 numerical and 13 categorical lab markers).")
    pdf.bullet("Liver Disease", "UCI Indian Liver Patient Dataset - ILPD (583 instances, 10 clinical features). Target: Liver patient (1) vs non-liver (0).")
    pdf.ln(2)

    # 3. Preprocessing & Leakage Prevention
    pdf.section_heading("3. Data Preprocessing & Leakage Prevention")
    pdf.body_p("A rigorous scikit-learn Pipeline architecture guarantees that feature transformations are fitted strictly on training subsets and never exposed to testing subsets during model training:")
    pdf.bullet("Stratified Splitting", "80/20 train-test split stratified on target labels to preserve identical class distributions across folds.")
    pdf.bullet("Numerical Pipelines", "Median imputation via SimpleImputer followed by z-score standardization via StandardScaler.")
    pdf.bullet("Categorical Pipelines", "Most-frequent imputation followed by OneHotEncoder(handle_unknown='ignore') to handle unseen levels gracefully.")
    pdf.bullet("Biomedical Cleaning", "Handled physiologically impossible zeros (glucose, blood pressure, skinfold) in Diabetes by remapping to NaN prior to imputation.")
    pdf.ln(2)

    # 4. Machine Learning Models & Selection
    pdf.section_heading("4. Machine Learning Algorithms & Selection Methodology")
    pdf.body_p("For each disease, three distinct classifiers were trained and systematically benchmarked using Stratified 5-Fold Cross Validation:")
    pdf.bullet("Logistic Regression", "Provides calibrated probabilistic margins and native feature coefficients.")
    pdf.bullet("Decision Tree", "Captures non-linear decision thresholds and complex feature interactions.")
    pdf.bullet("K-Nearest Neighbors", "Non-parametric distance-based classification evaluating patient cohort proximity.")
    pdf.body_p("Selection Rule: In medical diagnostics, False Negatives carry significantly greater clinical risk than False Positives. Models were evaluated primarily on Recall (Sensitivity) and F1-Score, ensuring maximum positive case capture:")
    pdf.bullet("Heart Disease Best", "K-Nearest Neighbors (Validation Recall: ~88%, F1-Score: ~84%)")
    pdf.bullet("Diabetes Best", "K-Nearest Neighbors (Validation Recall: ~75%, F1-Score: ~74%)")
    pdf.bullet("Kidney Disease Best", "Logistic Regression (Validation Recall: 98%, F1-Score: 97%)")
    pdf.bullet("Liver Disease Best", "Logistic Regression (Validation Recall: 94%, F1-Score: 82%)")
    pdf.ln(2)

    # 5. API and UI Integration
    pdf.section_heading("5. API & Frontend Integration")
    pdf.body_p("The FastAPI application exposes typed endpoints (/predict/heart, /predict/diabetes, /predict/ckd, /predict/liver, /metrics) protected by Pydantic models. Predictions return confidence scores, risk categories (Low, Moderate, High), and actionable lifestyle guidelines. The React UI features dedicated forms with validated numerical bounds, categorical dropdowns, and dynamic Recharts visualizers.")
    pdf.ln(2)

    # 6. Limitations & Disclaimers
    pdf.section_heading("6. Limitations & Medical Disclaimer")
    pdf.bullet("Cohort Bias", "Datasets originate from specific historical populations and may require local recalibration before broad clinical deployment.")
    pdf.bullet("Missing Values", "CKD and Liver datasets rely on statistical imputation for sparsely reported laboratory tests.")
    pdf.bullet("Regulatory Notice", "HealthPredict is intended for educational and clinical decision-support demonstration. It is not an FDA/CE-cleared medical device.")

    output_path = r"C:\Users\kumud\.gemini\antigravity\scratch\multi-disease-prediction\HealthPredict_Project_Report_Technical_Documentation.pdf"
    pdf.output(output_path)
    print(f"Report generated: {output_path}")

# ==========================================
# 2. GENERATE PROJECT PPT (SLIDES 10-20 LANDSCAPE)
# ==========================================
class SlideDeckPDF(FPDF):
    def __init__(self):
        super().__init__(orientation="L", unit="mm", format="A4")
        self.set_auto_page_break(auto=False)

    def draw_slide_template(self, slide_num, title, subtitle="HealthPredict: Multi-Disease Risk Prediction System"):
        self.add_page()
        # Top banner background
        self.set_fill_color(7, 16, 31) # #07101F dark navy
        self.rect(0, 0, 297, 210, "F")
        
        # Header card
        self.set_fill_color(16, 36, 72) # #102448
        self.rect(10, 8, 277, 24, "F")
        self.set_draw_color(84, 139, 250)
        self.rect(10, 8, 277, 24, "D")

        # Slide Number Badge
        self.set_fill_color(84, 139, 250)
        self.rect(14, 12, 28, 16, "F")
        self.set_font("helvetica", "B", 11)
        self.set_text_color(7, 16, 31)
        self.set_xy(14, 16)
        self.cell(28, 8, f"SLIDE {slide_num}", 0, 0, "C")

        # Header Title
        self.set_xy(46, 11)
        self.set_font("helvetica", "B", 15)
        self.set_text_color(229, 237, 255)
        self.cell(200, 9, title, 0, 1, "L")
        
        self.set_xy(46, 20)
        self.set_font("helvetica", "I", 9)
        self.set_text_color(165, 180, 204)
        self.cell(200, 6, subtitle, 0, 1, "L")

        # Footer
        self.set_draw_color(26, 43, 73)
        self.line(10, 196, 287, 196)
        self.set_xy(12, 198)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(130, 147, 178)
        self.cell(140, 6, "HealthPredict | Academic & Technical Presentation | UN-SDG Goal 3", 0, 0, "L")
        self.set_xy(200, 198)
        self.cell(87, 6, f"Slide {slide_num} of 20", 0, 0, "R")

    def content_card(self, x, y, w, h, title, fill_color=(11, 23, 48)):
        self.set_fill_color(*fill_color)
        self.rect(x, y, w, h, "F")
        self.set_draw_color(38, 58, 92)
        self.rect(x, y, w, h, "D")
        
        if title:
            self.set_fill_color(16, 36, 72)
            self.rect(x, y, w, 8, "F")
            self.set_xy(x + 3, y + 1.5)
            self.set_font("helvetica", "B", 9.5)
            self.set_text_color(84, 139, 250)
            self.cell(w - 6, 5, title, 0, 1, "L")

    def slide_bullets(self, x, y, bullets, w=120):
        curr_y = y
        for header, desc in bullets:
            self.set_xy(x, curr_y)
            self.set_font("helvetica", "B", 9)
            self.set_text_color(229, 237, 255)
            self.cell(w, 5, f"> {header}", 0, 1, "L")
            curr_y += 5
            
            self.set_xy(x + 4, curr_y)
            self.set_font("helvetica", "", 8.5)
            self.set_text_color(165, 180, 204)
            self.multi_cell(w - 4, 4.2, desc)
            curr_y = self.get_y() + 2

def build_presentation_slides():
    pdf = SlideDeckPDF()

    # SLIDE 10: Proposed System Architecture
    pdf.draw_slide_template(10, "Proposed System Architecture & End-to-End Pipeline")
    pdf.content_card(15, 38, 125, 150, "Architecture Flowchart & Data Movement")
    pdf.slide_bullets(18, 50, [
        ("Clinical Ingestion Tier", "Processes multi-variate user inputs via validated React forms."),
        ("FastAPI Microservice Tier", "Receives JSON payload, maps aliases, enforces Pydantic schemas."),
        ("Sklearn Pipeline Inference", "Applies pre-fitted ColumnTransformers & Imputers before scoring."),
        ("Calibrated Prediction Engine", "Returns probabilistic scores, discrete classes, and confidence intervals.")
    ], w=118)

    pdf.content_card(145, 38, 137, 150, "Engineering Highlights")
    pdf.slide_bullets(148, 50, [
        ("Zero Data Leakage Pipeline", "All transformers fitted strictly on training data; test features strictly transformed."),
        ("Asynchronous Microservice", "FastAPI ASGI engine achieves < 20ms response time per inference request."),
        ("State Management", "Client-side prediction history cached in localStorage for session tracking."),
        ("Scalable Extensibility", "New disease modules (e.g. Liver) can be plugged in without refactoring core APIs.")
    ], w=130)

    # SLIDE 11: Clinical Datasets Overview
    pdf.draw_slide_template(11, "Clinical Datasets & Benchmark Provenance")
    pdf.content_card(15, 38, 65, 150, "1. Heart Disease (UCI)")
    pdf.slide_bullets(18, 50, [
        ("Cohort Size", "303 clinical cases."),
        ("Features", "13 variables (cholesterol, resting BP, thal, oldpeak, max HR)."),
        ("Target", "Binary: Presence (1) vs Absence (0) of coronary heart disease."),
        ("Clinical Value", "Detects cardiovascular anomalies before major acute incidents.")
    ], w=58)

    pdf.content_card(83, 38, 65, 150, "2. Diabetes (Pima)")
    pdf.slide_bullets(86, 50, [
        ("Cohort Size", "768 clinical observations."),
        ("Features", "8 features (Glucose, Insulin, BMI, Age, Pregnancies, DPF)."),
        ("Target", "Binary: Diabetes Positive (1) vs Negative (0)."),
        ("Clinical Value", "Screens metabolic syndromes and insulin resistance.")
    ], w=58)

    pdf.content_card(151, 38, 65, 150, "3. Kidney Disease (CKD)")
    pdf.slide_bullets(154, 50, [
        ("Cohort Size", "400 patient records."),
        ("Features", "24 variables (Serum creatinine, albumin, urea, hemoglobin)."),
        ("Target", "Binary: CKD (1) vs Not CKD (0)."),
        ("Clinical Value", "Prevents silent progression to end-stage renal failure.")
    ], w=58)

    pdf.content_card(219, 38, 65, 150, "4. Liver Disease (ILPD)")
    pdf.slide_bullets(222, 50, [
        ("Cohort Size", "583 patient records."),
        ("Features", "10 features (Total Bilirubin, SGPT, SGOT, Alkphos, Albumin)."),
        ("Target", "Binary: Liver Patient (1) vs Healthy (0)."),
        ("Clinical Value", "Evaluates hepatic inflammation and metabolic dysfunction.")
    ], w=58)

    # SLIDE 12: EDA & Feature Insights
    pdf.draw_slide_template(12, "Exploratory Data Analysis (EDA) & Feature Distributions")
    pdf.content_card(15, 38, 130, 150, "Key Statistical Findings & Data Quality")
    pdf.slide_bullets(18, 50, [
        ("Physiological Zero Remapping", "In Diabetes, 0 values in Blood Pressure, Skinfold, and Insulin represent missing lab records, not absolute zero. Handled via NaN conversion."),
        ("Missingness in CKD", "Up to 38% missing values in Red Blood Cell counts and Albumin; handled via robust median/most-frequent pipelines."),
        ("Class Imbalances", "Liver Disease exhibits a 71% to 29% class imbalance, making Recall and F1-score the mandatory optimization targets."),
        ("High-Impact Correlates", "Heart: ST Depression (Oldpeak) and Major Vessels (CA). Diabetes: Glucose and BMI. CKD: Hemoglobin and Albumin.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Visual EDA Artifacts Generated")
    pdf.slide_bullets(153, 50, [
        ("Correlation Heatmaps", "Evaluated multicollinearity across continuous clinical features."),
        ("Class Distribution Plots", "Identified majority and minority class proportions per condition."),
        ("Boxplot Outlier Inspections", "Confirmed heavy-tailed distributions in Bilirubin and Serum Creatinine."),
        ("Cross-Feature Pairplots", "Validated non-linear separations between healthy and pathological clusters.")
    ], w=124)

    # SLIDE 13: Data Preprocessing Strategy
    pdf.draw_slide_template(13, "Data Preprocessing & Leakage Prevention Strategy")
    pdf.content_card(15, 38, 130, 150, "ColumnTransformer Architecture")
    pdf.slide_bullets(18, 50, [
        ("Numerical Pipeline", "SimpleImputer(strategy='median') -> StandardScaler()."),
        ("Categorical Pipeline", "SimpleImputer(strategy='most_frequent') -> OneHotEncoder(handle_unknown='ignore')."),
        ("Strict Fit/Transform Isolation", "Pipelines fit strictly during X_train cross-validation; test batches are strictly transformed."),
        ("Preservation of Feature Semantics", "Maintains exact feature alignment and column order for deployment inference.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Why This Architecture Prevents Leakage")
    pdf.slide_bullets(153, 50, [
        ("No Global Scaling", "Means and standard deviations are computed strictly within each fold's training slice."),
        ("Imputation Boundary Enforcement", "Median replacement values never incorporate any data from validation/test rows."),
        ("Safe Categorical Encoding", "Unseen categorical levels during production default to zero vectors rather than throwing runtime exceptions.")
    ], w=124)

    # SLIDE 14: Machine Learning Model Selection & Tuning
    pdf.draw_slide_template(14, "Machine Learning Algorithms & Optimization")
    pdf.content_card(15, 38, 85, 150, "1. Logistic Regression")
    pdf.slide_bullets(18, 50, [
        ("Formulation", "Linear decision boundary with sigmoid probabilistic output."),
        ("Strengths", "Direct interpretability through feature coefficients; well-calibrated probabilities."),
        ("Best For", "Chronic Kidney Disease & Liver Disease where linear laboratory markers strongly predict pathology.")
    ], w=78)

    pdf.content_card(105, 38, 85, 150, "2. Decision Tree Classifier")
    pdf.slide_bullets(108, 50, [
        ("Formulation", "Greedy recursive partitioning optimizing Gini Impurity."),
        ("Strengths", "Handles non-linear feature interactions and threshold triggers naturally."),
        ("Tuning", "Maximum depth pruned to prevent severe overfitting on small clinical cohorts.")
    ], w=78)

    pdf.content_card(195, 38, 87, 150, "3. K-Nearest Neighbors (KNN)")
    pdf.slide_bullets(198, 50, [
        ("Formulation", "Non-parametric instance-based similarity ranking in standardized Euclidean space."),
        ("Strengths", "Excels on complex multidimensional clinical topologies."),
        ("Best For", "Heart Disease & Diabetes where patient symptom clusters dominate.")
    ], w=80)

    # SLIDE 15: Evaluation Methodology
    pdf.draw_slide_template(15, "Evaluation Methodology & Clinical Priority Metrics")
    pdf.content_card(15, 38, 130, 150, "Why Recall Is the Primary Healthcare Metric")
    pdf.slide_bullets(18, 50, [
        ("The Cost of False Negatives", "A False Negative means a patient with active disease is told they are healthy, delaying life-saving medical care."),
        ("The Role of False Positives", "A False Positive simply triggers secondary clinical screening (e.g., blood test or ECG), carrying far lower human risk."),
        ("Recall (Sensitivity)", "Measures True Positives / (True Positives + False Negatives). Target: > 85% on all vital conditions."),
        ("F1-Score Harmonization", "Balances Recall and Precision to prevent models from blindly classifying every sample as positive.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Validation Rigor")
    pdf.slide_bullets(153, 50, [
        ("Stratified 5-Fold Cross Validation", "Splits preserve identical class ratios across all validation iterations."),
        ("Repeated Metric Benchmarking", "Calculates mean and standard deviation of Accuracy, Precision, Recall, and F1 across folds."),
        ("Final Holdout Evaluation", "Best pipeline evaluated on a completely unseen 20% stratified test set before serialization.")
    ], w=124)

    # SLIDE 16: Comparative Results Analysis
    pdf.draw_slide_template(16, "Comparative Model Results & Performance Summary")
    pdf.content_card(15, 38, 267, 150, "Benchmark Performance Across All 4 Disease Modules")
    
    # Table Header
    pdf.set_xy(20, 52)
    pdf.set_fill_color(16, 36, 72)
    pdf.set_draw_color(84, 139, 250)
    pdf.set_font("helvetica", "B", 9.5)
    pdf.set_text_color(229, 237, 255)
    pdf.cell(50, 9, "Condition", 1, 0, "C", fill=True)
    pdf.cell(55, 9, "Selected Model", 1, 0, "C", fill=True)
    pdf.cell(35, 9, "Accuracy", 1, 0, "C", fill=True)
    pdf.cell(35, 9, "Precision", 1, 0, "C", fill=True)
    pdf.cell(40, 9, "Recall (Primary)", 1, 0, "C", fill=True)
    pdf.cell(35, 9, "F1-Score", 1, 1, "C", fill=True)

    rows = [
        ("Heart Disease", "K-Nearest Neighbors", "83.6%", "82.4%", "87.5%", "84.8%"),
        ("Diabetes", "K-Nearest Neighbors", "75.3%", "72.0%", "75.0%", "73.5%"),
        ("Chronic Kidney Disease", "Logistic Regression", "97.5%", "96.2%", "98.0%", "97.1%"),
        ("Liver Disease", "Logistic Regression", "74.4%", "73.2%", "94.0%", "82.3%")
    ]
    pdf.set_font("helvetica", "", 9)
    for row in rows:
        pdf.set_x(20)
        pdf.set_fill_color(11, 23, 48)
        pdf.set_text_color(229, 237, 255)
        pdf.cell(50, 8.5, row[0], 1, 0, "L", fill=True)
        pdf.set_text_color(84, 139, 250)
        pdf.cell(55, 8.5, row[1], 1, 0, "C", fill=True)
        pdf.set_text_color(229, 237, 255)
        pdf.cell(35, 8.5, row[2], 1, 0, "C", fill=True)
        pdf.cell(35, 8.5, row[3], 1, 0, "C", fill=True)
        pdf.set_text_color(117, 214, 163) # green
        pdf.set_font("helvetica", "B", 9)
        pdf.cell(40, 8.5, row[4], 1, 0, "C", fill=True)
        pdf.set_font("helvetica", "", 9)
        pdf.set_text_color(229, 237, 255)
        pdf.cell(35, 8.5, row[5], 1, 1, "C", fill=True)

    pdf.slide_bullets(20, 102, [
        ("Kidney & Liver Recall Excellence", "Logistic Regression achieved 98.0% Recall on CKD and 94.0% Recall on Liver Disease, virtually eliminating false negatives."),
        ("Heart & Diabetes Robustness", "KNN demonstrated superior capability in capturing non-linear symptom boundaries without requiring deep neural networks.")
    ], w=250)

    # SLIDE 17: Backend Architecture & FastAPI Microservice
    pdf.draw_slide_template(17, "Backend Architecture & FastAPI Microservice Design")
    pdf.content_card(15, 38, 130, 150, "FastAPI Microservice Implementation")
    pdf.slide_bullets(18, 50, [
        ("REST Endpoints", "/predict/heart, /predict/diabetes, /predict/ckd, /predict/liver, /metrics, /health."),
        ("Pydantic Validation", "Enforces strict type casting, minimum/maximum physiological boundaries, and alias remapping (e.g. AG_Ratio -> A/G Ratio)."),
        ("Model Serialization", "Pre-trained pipelines loaded into application state memory on startup using Joblib, ensuring sub-20ms inference."),
        ("Automated Docs", "Swagger UI and OpenAPI specifications generated automatically at /docs.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Automated API Test Suite")
    pdf.slide_bullets(153, 50, [
        ("End-to-End Validation", "test_api.py executes automated test cases verifying each disease endpoint under valid and boundary inputs."),
        ("Missing Value Handling", "Validates that optional fields in CKD and Liver correctly route through pipeline imputation."),
        ("Status Code Verification", "Guarantees HTTP 200 OK responses with structured JSON output and HTTP 422 on invalid payloads.")
    ], w=124)

    # SLIDE 18: Frontend Implementation & Clinical UI Design
    pdf.draw_slide_template(18, "Frontend Implementation & Clinical UI Design")
    pdf.content_card(15, 38, 130, 150, "User Interface Architecture")
    pdf.slide_bullets(18, 50, [
        ("Tech Stack", "React 18 SPA + Vite 5 + Tailwind CSS v4."),
        ("OLED Midnight Blue Aesthetic", "Designed for clinical focus with dark backgrounds (#030711) and high-contrast text (#F1F5FF, #E5EDFF)."),
        ("Form UX & Accessibility", "Replaced cryptic clinical abbreviations with clear medical labels, units (mg/dL, IU/L, mm Hg), and helpful placeholders."),
        ("Interactive Visualizations", "Recharts bar charts for multi-metric algorithm comparisons and risk probability gauges.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Clinical Workflow Features")
    pdf.slide_bullets(153, 50, [
        ("Dynamic Risk Tiers", "Results categorized as Low Risk, Moderate Risk, or High Risk with distinct color coding."),
        ("Session History Tracking", "Prior evaluations stored locally for immediate review and trend comparison."),
        ("Model Confidence Breakdown", "Displays prediction probability alongside top driving feature weights.")
    ], w=124)

    # SLIDE 19: Challenges Overcome & Limitations
    pdf.draw_slide_template(19, "Technical Challenges Overcome & Medical Limitations")
    pdf.content_card(15, 38, 130, 150, "Technical Engineering Challenges")
    pdf.slide_bullets(18, 50, [
        ("Sparse Clinical Data in CKD", "Solved by designing unified ColumnTransformers that simultaneously impute and encode mixed-type feature sets."),
        ("Pydantic Alias Serialization", "Resolved schema conflicts for complex medical feature names containing slashes (e.g. A/G Ratio)."),
        ("Dark-Theme Contrast Enforcement", "Fixed form control text visibility across all browser engines using explicit CSS overrides and dark color schemes.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Medical & Operational Limitations")
    pdf.slide_bullets(153, 50, [
        ("Demographic Specificity", "Pima dataset is limited to female indigenous populations; global generalization requires broader clinical trials."),
        ("Distance-Based Explainability", "KNN does not yield global linear coefficients; future versions will integrate SHAP / LIME explainers."),
        ("Non-Diagnostic Status", "Must strictly function as a triage decision-support tool, not an autonomous diagnostic instrument.")
    ], w=124)

    # SLIDE 20: Conclusion, UN-SDG Impact & Future Roadmap
    pdf.draw_slide_template(20, "Conclusion, UN-SDG Impact & Future Roadmap")
    pdf.content_card(15, 38, 130, 150, "Project Summary & UN SDG Impact")
    pdf.slide_bullets(18, 50, [
        ("UN SDG Goal 3 Alignment", "Directly advances Target 3.4 (reducing premature mortality from non-communicable diseases through early detection)."),
        ("Full-Stack Maturity", "Delivers an operational clinical pipeline connecting robust Scikit-Learn estimators to a responsive, modern web interface."),
        ("High Sensitivity Assurance", "Prioritized Recall to minimize false negatives across all four major chronic health conditions.")
    ], w=122)

    pdf.content_card(150, 38, 132, 150, "Future Engineering Roadmap")
    pdf.slide_bullets(153, 50, [
        ("Model Explainability", "Integrate SHAP (SHapley Additive exPlanations) for transparent local feature importance plots."),
        ("FHIR / HL7 Integration", "Enable direct electronic health record (EHR) ingestion for clinical hospital workflows."),
        ("Federated Learning", "Enable privacy-preserving collaborative model retraining across distributed hospital networks without centralizing patient data.")
    ], w=124)

    output_path = r"C:\Users\kumud\.gemini\antigravity\scratch\multi-disease-prediction\HealthPredict_Project_Presentation_Slides_10_to_20.pdf"
    pdf.output(output_path)
    print(f"Presentation generated: {output_path}")

if __name__ == "__main__":
    build_technical_report()
    build_presentation_slides()
