import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import joblib

# ---------- Load model ----------
model = joblib.load("crop_recommendation_model.pkl")

# ---------- Page Config ----------
st.set_page_config(page_title="AI Crop Recommendation System", layout="wide")

# ---------- Header ----------
st.markdown(
    """
    <div style='text-align:center;'>
        <img src='https://cdn-icons-png.flaticon.com/512/4712/4712100.png' width='100'/>
        <h1 style='font-size:40px;'>🌾 AI Crop Recommendation System</h1>
        <p style='font-size:18px;color:#BBBBBB;'>Get the best crop suggestions based on soil & weather conditions</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Sidebar Inputs ----------
with st.sidebar:
    st.header("🧪 Enter Soil & Rainfall Data")

    N = st.slider("Nitrogen (N)", 0, 140, 90)
    P = st.slider("Phosphorus (P)", 0, 140, 77)
    K = st.slider("Potassium (K)", 0, 200, 178)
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

    # ---------- Result Box ----------
    st.markdown(
        f"""
        <div style='background-color:#d6f5d6;
                    border-left:6px solid #4CAF50;
                    padding:20px;
                    border-radius:10px;
                    margin-top:10px;'>
            <h2 style='color:#2e7d32;'>🌱 Recommended Crop: 
                <b style='color:#1b5e20;font-size:28px;'>{prediction}</b>
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Yield & Income ----------
    estimated_yield = round(np.random.uniform(10, 25), 1)
    estimated_income = estimated_yield * 1940

    st.markdown(
        f"""
        <div style="display:flex;gap:20px;margin-top:15px;">
            <div style="background-color:#2196F3;color:white;
                        padding:15px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>🌾 Estimated Yield</h4>
                <h2>{estimated_yield} quintals/acre</h2>
            </div>
            <div style="background-color:#4CAF50;color:white;
                        padding:15px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>💰 Estimated Income</h4>
                <h2>₹{estimated_income:,.0f} INR/acre</h2>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Prediction History ----------
    history = pd.DataFrame({
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M")],
        "City": [city],
        "Nitrogen (N)": [N],
        "Phosphorus (P)": [P],
        "Potassium (K)": [K],
        "pH": [ph],
        "Temperature (°C)": [temperature],
        "Humidity (%)": [humidity],
        "Rainfall (mm)": [rainfall],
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

    st.markdown("### 📜 Prediction History")
    st.dataframe(st.session_state["history"])

# ---------- Styling ----------
st.markdown("""
    <style>
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #1E1E1E;
            color: white;
        }
        .stSlider label, .stNumberInput label, .stTextInput label {
            color: white !important;
        }
        .stSlider .css-1gv3huu, .stNumberInput input, .stTextInput input {
            color: red !important;
        }
        /* Button */
        button[kind="primary"] {
            background-color: #2e7d32 !important;
            color: white !important;
            border-radius: 8px;
        }
        /* Main background */
        .main {
            background-color: #121212;
        }
    </style>
    """, unsafe_allow_html=True)
=======
import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import joblib

# ---------- Load model ----------
model = joblib.load("crop_recommendation_model.pkl")

# ---------- Page Config ----------
st.set_page_config(page_title="AI Crop Recommendation System", layout="wide")

# ---------- Header ----------
st.markdown(
    """
    <div style='text-align:center;'>
        <img src='https://cdn-icons-png.flaticon.com/512/4712/4712100.png' width='100'/>
        <h1 style='font-size:40px;'>🌾 AI Crop Recommendation System</h1>
        <p style='font-size:18px;color:#BBBBBB;'>Get the best crop suggestions based on soil & weather conditions</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Sidebar Inputs ----------
with st.sidebar:
    st.header("🧪 Enter Soil & Rainfall Data")

    N = st.slider("Nitrogen (N)", 0, 140, 90)
    P = st.slider("Phosphorus (P)", 0, 140, 77)
    K = st.slider("Potassium (K)", 0, 200, 178)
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

    # ---------- Result Box ----------
    st.markdown(
        f"""
        <div style='background-color:#d6f5d6;
                    border-left:6px solid #4CAF50;
                    padding:20px;
                    border-radius:10px;
                    margin-top:10px;'>
            <h2 style='color:#2e7d32;'>🌱 Recommended Crop: 
                <b style='color:#1b5e20;font-size:28px;'>{prediction}</b>
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Yield & Income ----------
    estimated_yield = round(np.random.uniform(10, 25), 1)
    estimated_income = estimated_yield * 1940

    st.markdown(
        f"""
        <div style="display:flex;gap:20px;margin-top:15px;">
            <div style="background-color:#2196F3;color:white;
                        padding:15px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>🌾 Estimated Yield</h4>
                <h2>{estimated_yield} quintals/acre</h2>
            </div>
            <div style="background-color:#4CAF50;color:white;
                        padding:15px;border-radius:10px;
                        text-align:center;flex:1;">
                <h4>💰 Estimated Income</h4>
                <h2>₹{estimated_income:,.0f} INR/acre</h2>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Prediction History ----------
    history = pd.DataFrame({
        "Date": [datetime.now().strftime("%Y-%m-%d %H:%M")],
        "City": [city],
        "Nitrogen (N)": [N],
        "Phosphorus (P)": [P],
        "Potassium (K)": [K],
        "pH": [ph],
        "Temperature (°C)": [temperature],
        "Humidity (%)": [humidity],
        "Rainfall (mm)": [rainfall],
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

    st.markdown("### 📜 Prediction History")
    st.dataframe(st.session_state["history"])

# ---------- Styling ----------
st.markdown("""
    <style>
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #1E1E1E;
            color: white;
        }
        .stSlider label, .stNumberInput label, .stTextInput label {
            color: white !important;
        }
        .stSlider .css-1gv3huu, .stNumberInput input, .stTextInput input {
            color: red !important;
        }
        /* Button */
        button[kind="primary"] {
            background-color: #2e7d32 !important;
            color: white !important;
            border-radius: 8px;
        }
        /* Main background */
        .main {
            background-color: #121212;
        }
    </style>
    """, unsafe_allow_html=True
