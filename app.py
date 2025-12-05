import streamlit as st
import pandas as pd
import joblib

model = joblib.load("weather_temp_model.pkl")

st.title("Weather Temperature Prediction")
st.write("Aplikasi ini memprediksi suhu harian berdasarkan variabel cuaca.")

# Input user
tempmax = st.number_input("Temperatur Maksimum (°C)", 0.0, 50.0, 30.0)
tempmin = st.number_input("Temperatur Minimum (°C)", -10.0, 30.0, 20.0)
humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)
windspeed = st.number_input("Wind Speed (km/h)", 0.0, 100.0, 10.0)
sealevelpressure = st.number_input("Sea Level Pressure (hPa)", 900.0, 1100.0, 1010.0)

conditions_list = ["Clear", "Partially cloudy", "Overcast", "Rain", "Snow"]
conditions = st.selectbox("Weather Condition", conditions_list)

data = pd.DataFrame({
    "tempmax": [tempmax],
    "tempmin": [tempmin],
    "humidity": [humidity],
    "windspeed": [windspeed],
    "sealevelpressure": [sealevelpressure],
    "conditions": [conditions]
})

if st.button("Prediksi Suhu"):
    pred = model.predict(data)[0]
    st.success(f"Prediksi Suhu: {pred:.2f} °C")
