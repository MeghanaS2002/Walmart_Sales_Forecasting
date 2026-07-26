# 📈 Walmart Weekly Sales Forecasting

An end-to-end Machine Learning project that predicts Walmart's weekly sales using historical sales, store, and economic data. The project covers the complete data science workflow—from data preprocessing and feature engineering to model development, explainable AI, and deployment using Streamlit.

---

## 📌 Project Overview

Accurate sales forecasting helps retailers:

- Improve inventory planning
- Reduce stock shortages and overstocking
- Optimize staffing and logistics
- Plan promotional campaigns
- Make data-driven business decisions

This project predicts **Weekly Sales** for Walmart stores using machine learning models and provides an interactive dashboard for making predictions.

---

## 🎯 Problem Statement

Forecast weekly sales for Walmart stores by leveraging historical sales data, store information, markdown events, and macroeconomic indicators.

---

## 📂 Project Structure

```text
Walmart-Sales-Forecasting/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── models/
│   ├── random_forest_model.pkl
│   ├── feature_columns.pkl
│   └── model_results.csv
│
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_EDA.ipynb
│   ├── 04_Feature_Engineering.ipynb
│   ├── 05_Model_Building.ipynb
│   ├── 06_Model_Comparison.ipynb
│   ├── 07_SHAP_Analysis.ipynb
│   └── 08_Model_Saving.ipynb
│
├── README.md
└── requirements.txt
```

---

# 📊 Dataset

The project uses four datasets:

- **train.csv**
- **test.csv**
- **stores.csv**
- **features.csv**

These datasets are merged to create a single dataset used for model training.

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- SHAP
- Joblib
- Streamlit

---

# 🔄 Project Workflow

### 1. Data Loading

- Loaded multiple datasets
- Merged datasets
- Converted Date column
- Data inspection

---

### 2. Data Cleaning

- Checked missing values
- Removed duplicates
- Investigated negative sales
- Outlier analysis using IQR

---

### 3. Exploratory Data Analysis (EDA)

Performed visual analysis on:

- Weekly Sales distribution
- Holiday vs Non-Holiday sales
- Monthly sales trends
- Store-wise sales
- Department-wise sales
- Correlation analysis

---

### 4. Feature Engineering

Created several predictive features including:

### Date Features

- Month
- Year
- Quarter
- Week
- DayOfWeek
- IsMonthStart
- IsMonthEnd

### Lag Features

- Lag_1
- Lag_2
- Lag_4

### Rolling Features

- Rolling_Mean_4
- Rolling_Mean_8
- Rolling_STD_4

### Cyclic Features

- Month_sin
- Month_cos
- Week_sin
- Week_cos

---

# 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

---

# 📈 Model Performance

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| Linear Regression | 1873.27 | 3381.58 | 0.9763 |
| Decision Tree | 1520.12 | 4507.62 | 0.9579 |
| Random Forest | **1381.43** | **2927.27** | **0.9822** |
| XGBoost | 1572.44 | 3127.38 | 0.9797 |

**Best Model:** Random Forest Regressor

---

# 🔍 Model Explainability

SHAP (SHapley Additive exPlanations) was used to interpret model predictions.

Visualizations include:

- SHAP Summary Plot
- SHAP Feature Importance
- SHAP Waterfall Plot

This improves transparency and helps understand how each feature influences predictions.

---

# 📱 Streamlit Dashboard

A user-friendly Streamlit application was developed to:

- Select store details
- Enter business features
- Predict weekly sales
- Display predicted sales instantly

---

# 📁 Saved Models

The project saves:

- Trained Random Forest Model
- Feature Columns
- Model Evaluation Results

using Joblib.

---

# 🚀 How to Run

## Clone Repository

```bash
git clone <repository-url>
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit

```bash
python -m streamlit run app/app.py
```

---

# 📌 Key Features

- End-to-End Machine Learning Pipeline
- Time Series Feature Engineering
- Model Comparison
- Explainable AI using SHAP
- Model Serialization
- Interactive Streamlit Dashboard

---

# 📷 Screenshots

Add screenshots of:

- Streamlit Dashboard
- SHAP Summary Plot
- Feature Importance
- Model Comparison
- Prediction Output

inside the `images/` folder.

---

# 📈 Future Improvements

- Hyperparameter tuning using Optuna
- Time-series cross-validation
- Automated lag feature generation
- Model monitoring
- Cloud deployment
- Real-time prediction API

---

# 👩‍💻 Author

**Meghana SI**

MCA Student | Aspiring Data Scientist | Machine Learning Enthusiast

Skills:

- Python
- Machine Learning
- Data Science
- SQL
- Scikit-learn
- XGBoost
- Streamlit
- SHAP

---

## ⭐ If you found this project useful, consider giving it a Star!