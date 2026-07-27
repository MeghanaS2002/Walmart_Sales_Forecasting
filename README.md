# 📈 Walmart Weekly Sales Forecasting

An end-to-end Machine Learning project that predicts Walmart's weekly sales using historical sales, store information, promotional markdowns, and macroeconomic indicators. This project demonstrates the complete machine learning lifecycle—from data preprocessing and feature engineering to model development, explainable AI (SHAP), model serialization, and deployment using Streamlit.

**🔗 GitHub Repository:**  
https://github.com/MeghanaS2002/Walmart_Sales_Forecasting

---

# 📌 Project Overview

Accurate sales forecasting helps retailers:

- Improve inventory planning
- Reduce stock shortages and overstocking
- Optimize staffing and logistics
- Plan promotional campaigns
- Support data-driven business decisions

This project predicts **weekly sales for Walmart stores** using machine learning techniques and provides an interactive Streamlit dashboard for real-time predictions.

---

# 🎯 Problem Statement

Forecast weekly sales for Walmart stores using historical sales data, store information, markdown events, and macroeconomic indicators to improve retail planning and business decision-making.

---

# 📂 Project Structure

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
├── requirements.txt
└── .gitignore
```

---

# 📊 Dataset

This project uses the Walmart Store Sales Forecasting dataset consisting of:

- train.csv
- test.csv
- stores.csv
- features.csv

These datasets are merged into a single dataset used for training and evaluating machine learning models.

**Dataset Source:**  
https://www.kaggle.com/competitions/walmart-recruiting-store-sales-forecasting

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

## 1. Data Loading

- Loaded multiple datasets
- Merged datasets
- Converted Date column
- Data inspection

---

## 2. Data Cleaning

- Checked missing values
- Removed duplicate records
- Investigated negative sales
- Performed outlier detection using IQR

---

## 3. Exploratory Data Analysis (EDA)

Performed visual analysis on:

- Weekly Sales Distribution
- Holiday vs Non-Holiday Sales
- Monthly Sales Trends
- Store-wise Sales
- Department-wise Sales
- Correlation Analysis

---

## 4. Feature Engineering

Created multiple predictive features.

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

### Rolling Statistics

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

The following regression models were trained and evaluated:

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
| **Random Forest** | **1381.43** | **2927.27** | **0.9822** |
| XGBoost | 1572.44 | 3127.38 | 0.9797 |

## 🏆 Best Model

**Random Forest Regressor**

- MAE: **1381.43**
- RMSE: **2927.27**
- R² Score: **0.9822**

---

# 🔍 Model Explainability

To improve transparency and interpretability, SHAP (SHapley Additive exPlanations) was used.

Generated visualizations include:

- SHAP Summary Plot
- SHAP Feature Importance
- SHAP Waterfall Plot

These explain how each feature contributes to the model's predictions.

---

# 📱 Streamlit Dashboard

An interactive Streamlit application was developed to:

- Select store details
- Enter business features
- Predict weekly sales
- Display predicted sales instantly
- Provide a clean and user-friendly interface

---

# 📁 Saved Models

The project saves:

- Feature Columns (`feature_columns.pkl`)
- Model Evaluation Results (`model_results.csv`)

using Joblib.

---

# 📌 Important Note

The trained **Random Forest model (`random_forest_model.pkl`)** is **not included** in this repository because its size exceeds GitHub's **100 MB** file upload limit.

To regenerate the trained model:

1. Open **notebooks/08_Model_Saving.ipynb**
2. Run all notebook cells.
3. The trained model will be saved automatically inside the **models/** folder.

---

# 🚀 How to Run

## Clone Repository

```bash
git clone https://github.com/MeghanaS2002/Walmart_Sales_Forecasting.git
```

## Navigate to Project Folder

```bash
cd Walmart_Sales_Forecasting
```

## Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Streamlit Application

```bash
python -m streamlit run app/app.py
```

---

# ⭐ Key Features

- End-to-End Machine Learning Pipeline
- Data Cleaning & Preprocessing
- Exploratory Data Analysis
- Advanced Feature Engineering
- Time-Series Inspired Features
- Multiple Model Comparison
- Explainable AI using SHAP
- Model Serialization with Joblib
- Interactive Streamlit Dashboard

---

# 📷 Screenshots

Add screenshots inside the **images/** folder and update the paths below.

### Dashboard

```markdown
![Dashboard](images/dashboard.png)
```

### Prediction Page

```markdown
![Prediction](images/prediction.png)
```

### SHAP Summary Plot

```markdown
![SHAP](images/shap_summary.png)
```

### Feature Importance

```markdown
![Feature Importance](images/feature_importance.png)
```

---

# 📈 Future Improvements

- Hyperparameter tuning using Optuna
- Time-Series Cross Validation
- Automated Feature Engineering
- Model Monitoring
- Cloud Deployment
- REST API Integration
- Real-Time Sales Forecasting

---

# 👩‍💻 Author

**Meghana SI**

**MCA Student | Aspiring AI/ML Engineer | Data Science Enthusiast**

### Skills

- Python
- Machine Learning
- Data Science
- SQL
- Scikit-learn
- XGBoost
- Streamlit
- SHAP

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful, please consider **starring ⭐ this repository**.

Thank you for visiting!