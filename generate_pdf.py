from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 15)
        self.cell(0, 10, "Partial Code Implementation: Preprocessing & EDA", 0, 1, "C")
        self.ln(5)

    def chapter_title(self, title):
        self.set_font("helvetica", "B", 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 8, title, 0, 1, "L", fill=True)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font("courier", "", 9)
        self.multi_cell(0, 5, body)
        self.ln(5)

pdf = PDF()
pdf.add_page()

eda_code = """import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset (Example: Heart Disease)
print("Loading Heart Disease Dataset...")
df = pd.read_csv("data/heart.csv")

# 2. Exploratory Data Analysis (EDA)
print("--- Dataset Info ---")
print(df.info())

print("\\n--- Summary Statistics ---")
print(df.describe())

print("\\n--- Checking for Missing Values ---")
print(df.isnull().sum())

# 3. Visualizing Class Distribution
plt.figure(figsize=(6, 4))
sns.countplot(x='target', data=df, palette='Set2')
plt.title("Target Variable Distribution (0 = No Disease, 1 = Disease)")
plt.show()

# 4. Correlation Matrix Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Feature Correlation Matrix")
plt.show()
"""

prep_code = """from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# 1. Separate Features and Target
X = df.drop(columns=['target'])
y = df['target']

# 2. Identify Numerical and Categorical Columns
num_cols = X.select_dtypes(include=['int64', 'float64']).columns
cat_cols = X.select_dtypes(include=['object', 'category']).columns

# 3. Create Preprocessing Pipelines
# Numerical features: Impute missing values with median, then scale
num_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='median')),
    ('scaler', StandardScaler())
])

# Categorical features: Impute missing values with most frequent, then one-hot encode
cat_pipeline = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

# 4. Combine Pipelines using ColumnTransformer
preprocessor = ColumnTransformer(
    transformers=[
        ('num', num_pipeline, num_cols),
        ('cat', cat_pipeline, cat_cols)
    ]
)

# 5. Split the data into Training and Testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 6. Apply Preprocessing to Training and Testing Data
# Fit on training data ONLY to prevent data leakage
X_train_processed = preprocessor.fit_transform(X_train)

# Transform testing data using the fitted preprocessor
X_test_processed = preprocessor.transform(X_test)

print(f"Processed Training Data Shape: {X_train_processed.shape}")
print(f"Processed Testing Data Shape: {X_test_processed.shape}")
"""

pdf.chapter_title("1. Exploratory Data Analysis (EDA)")
pdf.chapter_body(eda_code)

pdf.chapter_title("2. Data Preprocessing Pipeline")
pdf.chapter_body(prep_code)

pdf.output("Partial_Code_Implementation_Preprocessing_EDA.pdf")
print("PDF Generated successfully!")
