# Smart Farmer AI - Web App Version

import streamlit as st
from model import model

st.set_page_config(page_title="Smart Farmer AI", page_icon="🌱")

st.title("🌾 Smart Farmer AI")
st.write("AI-based crop yield prediction system")

rainfall = st.number_input("Enter rainfall (mm)", min_value=0.0)
temperature = st.number_input("Enter temperature (°C)", min_value=0.0)

if st.button("Predict Yield"):
    prediction = model.predict([[rainfall, temperature]])
    st.success(f"🌱 Predicted Crop Yield: {round(prediction[0], 2)} quintals/acre")

st.info("Built with Python, Machine Learning, and future Quantum AI vision 🚀")
