import streamlit as st
import pandas as pd
import joblib
import numpy as np

# -------------------------
# Page Settings
# -------------------------
st.set_page_config(
    page_title="Walmart Weekly Sales Forecasting",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

.main{
    background-color:#F8FAFC;
}

h1{
    color:#0053E2;
    font-weight:bold;
}

.metric-box{
    background:#FFFFFF;
    padding:15px;
    border-radius:12px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.15);
    text-align:center;
}

.prediction-box{
    background:#0053E2;
    color:white;
    padding:25px;
    border-radius:15px;
    text-align:center;
    font-size:30px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)
col1,col2 = st.columns([1,6])

with col1:
    st.image("images/walmart_logo.png", width=90)

with col2:
    st.title("Walmart Weekly Sales Forecasting")
    st.write("Machine Learning Powered Sales Prediction Dashboard")

# -------------------------
# Load Model
# -------------------------
model = joblib.load("models/random_forest_model.pkl")

# -------------------------
# Sidebar Inputs
# -------------------------
st.sidebar.image(
    "images/walmart_logo.png",
    width=130
)

st.sidebar.title("Prediction Inputs")

col1,col2,col3 = st.columns(3)

with col1:
    st.metric(
        "Model",
        "Random Forest"
    )

with col2:
    st.metric(
        "R² Score",
        "98.22%"
    )

with col3:
    st.metric(
        "RMSE",
        "2927"
    )
st.sidebar.markdown("---")

store = st.sidebar.number_input("Store", 1, 45, 1)
dept = st.sidebar.number_input("Department", 1, 100, 1)

isholiday = st.sidebar.selectbox("Holiday", [0, 1])

temperature = st.sidebar.slider(
    "Temperature",
    0.0,
    120.0,
    70.0
)

fuel_price = st.sidebar.slider(
    "Fuel Price",
    2.0,
    5.0,
    3.5
)

markdown1 = st.sidebar.number_input("MarkDown1", value=0.0)
markdown2 = st.sidebar.number_input("MarkDown2", value=0.0)
markdown3 = st.sidebar.number_input("MarkDown3", value=0.0)
markdown4 = st.sidebar.number_input("MarkDown4", value=0.0)
markdown5 = st.sidebar.number_input("MarkDown5", value=0.0)

cpi = st.sidebar.number_input("CPI", value=210.0)

unemployment = st.sidebar.number_input(
    "Unemployment",
    value=7.0
)

store_type = st.sidebar.selectbox(
    "Store Type",
    [0,1,2]
)

size = st.sidebar.number_input(
    "Store Size",
    value=150000
)

month = st.sidebar.slider(
    "Month",
    1,
    12,
    1
)

year = st.sidebar.selectbox(
    "Year",
    [2010,2011,2012]
)

quarter = st.sidebar.slider(
    "Quarter",
    1,
    4,
    1
)

dayofweek = st.sidebar.slider(
    "Day of Week",
    0,
    6,
    4
)

ismonthstart = st.sidebar.selectbox(
    "Month Start",
    [0,1]
)

ismonthend = st.sidebar.selectbox(
    "Month End",
    [0,1]
)

week = st.sidebar.slider(
    "Week",
    1,
    52,
    1
)

month_sin = np.sin(2 * np.pi * month / 12)
month_cos = np.cos(2 * np.pi * month / 12)

week_sin = np.sin(2 * np.pi * week / 52)
week_cos = np.cos(2 * np.pi * week / 52)

lag1 = st.sidebar.number_input("Lag 1", value=20000.0)
lag2 = st.sidebar.number_input("Lag 2", value=20000.0)
lag4 = st.sidebar.number_input("Lag 4", value=20000.0)

rolling4 = st.sidebar.number_input(
    "Rolling Mean 4",
    value=20000.0
)

rolling8 = st.sidebar.number_input(
    "Rolling Mean 8",
    value=20000.0
)

rollingstd4 = st.sidebar.number_input(
    "Rolling Std 4",
    value=5000.0
)

# -------------------------
# Prediction Data
# -------------------------
input_df = pd.DataFrame([[
    store,
    dept,
    isholiday,
    temperature,
    fuel_price,
    markdown1,
    markdown2,
    markdown3,
    markdown4,
    markdown5,
    cpi,
    unemployment,
    store_type,
    size,
    month,
    year,
    quarter,
    dayofweek,
    ismonthstart,
    ismonthend,
    week,

    lag1,
    lag2,
    lag4,

    rolling4,
    rolling8,
    rollingstd4,

    month_sin,
    month_cos,

    week_sin,
    week_cos
]], columns=[
    "Store",
    "Dept",
    "IsHoliday",
    "Temperature",
    "Fuel_Price",
    "MarkDown1",
    "MarkDown2",
    "MarkDown3",
    "MarkDown4",
    "MarkDown5",
    "CPI",
    "Unemployment",
    "Type",
    "Size",
    "Month",
    "Year",
    "Quarter",
    "DayOfWeek",
    "IsMonthStart",
    "IsMonthEnd",
    "Week",

    "Lag_1",
    "Lag_2",
    "Lag_4",

    "Rolling_Mean_4",
    "Rolling_Mean_8",
    "Rolling_STD_4",

    "Month_sin",
    "Month_cos",

    "Week_sin",
    "Week_cos"
])

# -------------------------
# Prediction
# -------------------------
if st.button("Predict Weekly Sales"):

    prediction = model.predict(input_df)

    st.markdown(f"""
<div class="prediction-box">

Predicted Weekly Sales

<h1>${prediction[0]:,.2f}</h1>

</div>
""", unsafe_allow_html=True)

st.write("---")
st.write("Developed using Random Forest Regression")