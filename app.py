import pandas as pd
import numpy as np
import joblib
from datetime import datetime
import streamlit as st

# ---------- Load model ----------
model = joblib.load("crop_recommendation_model.pkl")

# ---------- Page Config ----------
st.set_page_config(page_title="AI Crop Recommendation System", layout="wide")

# ---------- Header ----------
st.markdown(
    """ 
    <div style='text-align:center;'>
        <h1 style='font-size:42px;'>🌾 AI Crop Recommendation System</h1>
        <p style='font-size:18px;color:#CCCCCC;'>Get the best crop suggestions based on soil & weather conditions</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Sidebar Inputs ----------
with st.sidebar:
    st.header("🌱 Enter Soil & Rainfall Data")

    N = st.slider("Nitrogen (N)", 0, 140, 90)
    P = st.slider("Phosphorus (P)", 0, 140, 40)
    K = st.slider("Potassium (K)", 0, 200, 40)
    ph = st.slider("Soil pH", 0.0, 14.0, 6.5)
    temperature = st.slider("Temperature (°C)", 0.0, 50.0, 25.0)
    humidity = st.slider("Humidity (%)", 0.0, 100.0, 60.0)
    rainfall = st.number_input("Rainfall (mm)", 0.0, 400.0, 100.0)
    city = st.text_input("Enter City", "Bengaluru")

# ---------- Main Section ----------
st.markdown("## 🌿 Prediction Result")

if st.button("Predict Best Crop"):
    # Combine all inputs into feature array
    features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
    prediction = model.predict(features)[0]

    # ---------- Beautiful Result Box ----------
    st.markdown(
        f"""
        <div style='background-color:#e8f5e9;
                    border:2px solid #4CAF50;
                    border-radius:12px;
                    padding:25px;
                    text-align:center;
                    margin-top:15px;'>
            <h2 style='color:#2e7d32; font-size:28px;'>🌱 Recommended Crop: 
                <b style='color:#1b5e20;'>{prediction.title()}</b>
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Yield & Income Cards ----------
    estimated_yield = round(np.random.uniform(10, 25), 1)
    estimated_income = estimated_yield * 1940

    st.markdown(
        f"""
        <div style="display:flex;gap:20px;margin-top:15px;">
            <div style="background-color:#1976D2;color:white;
                        padding:20px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>🌾 Estimated Yield</h4>
                <h2>{estimated_yield} quintals/acre</h2>
            </div>
            <div style="background-color:#43A047;color:white;
                        padding:20px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>💰 Estimated Income</h4>
                <h2>₹{estimated_income:,.0f} INR/acre</h2>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Save History ----------
    history = pd.DataFrame({
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M")],
        "City": [city],
        "Temperature": [temperature],
        "Humidity": [humidity],
        "Rainfall": [rainfall],
        "Crop": [prediction],
        "Yield (q/acre)": [estimated_yield],
        "Income (₹/acre)": [estimated_income]
    })

    if "history" not in st.session_state:
        st.session_state["history"] = history
    else:
        st.session_state["history"] = pd.concat(
            [st.session_state["history"], history], ignore_index=True
        )

    # ---------- Display History ----------
    st.markdown("### 📜 Prediction History")
    st.dataframe(st.session_state["history"])

# ---------- Styling ----------
st.markdown(
    """ 
    <style>
    [data-testid="stSidebar"] {
        background-color: #1E1E1E;
        color: white;
    }
    .stSlider label, .stNumberInput label, .stTextInput label {
        color: white !important;
    }
    .stNumberInput input, .stTextInput input {
        background-color: #2b2b2b !important;
        color: white !important;
    }
    .main {
        background-color: #121212;
    }
    button[kind="primary"] {
        background-color: #4CAF50 !important;
        color: white !important;
        border-radius: 8px;
        font-size: 16px;
    } 
    </style>
    """,
    unsafe_allow_html=True
)

