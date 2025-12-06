import streamlit as st
import pandas as pd
import numpy as np
import joblib
import bz2
from pathlib import Path

# MUST BE THE FIRST STREAMLIT COMMAND
st.set_page_config(
    page_title="Crop Yield Prediction",
    page_icon="🌾",
    layout="centered"
)

# ------------------------------
# Load data for dropdown options
# ------------------------------
@st.cache_resource
def load_data():
    df = pd.read_csv("yield_df.csv")
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])
    return df

df = load_data()

# ------------------------------
# Load trained compressed model
# ------------------------------
@st.cache_resource
def load_model():
    model_path = Path("crop_yield_pipeline.pbz2")
    if not model_path.exists():
        st.error("Model file not found. Please upload 'crop_yield_pipeline.pbz2' to the models folder.")
        return None
    
    with bz2.BZ2File(model_path, "rb") as f:
        model = joblib.load(f)
    return model

model = load_model()

# ------------------------------
# Streamlit UI
# ------------------------------
st.title("🌾 AI-Powered Crop Yield Prediction")
st.write(
    "Predict **crop yield (hg/ha)** using rainfall, pesticides, temperature, region, crop type, and year "
    "from historical FAO datasets."
)

st.sidebar.header("Input Parameters")

areas = sorted(df["Area"].dropna().unique().tolist())
items = sorted(df["Item"].dropna().unique().tolist())

selected_area = st.sidebar.selectbox("Area (Country / Region)", areas)
selected_item = st.sidebar.selectbox("Crop (Item)", items)

year_min, year_max = int(df["Year"].min()), int(df["Year"].max())
year = st.sidebar.slider("Year", min_value=year_min, max_value=year_max, value=year_max)

avg_rain = st.sidebar.number_input(
    "Average Rainfall (mm/year)",
    min_value=float(df["average_rain_fall_mm_per_year"].min()),
    max_value=float(df["average_rain_fall_mm_per_year"].max()),
    value=float(df["average_rain_fall_mm_per_year"].median())
)

pesticides = st.sidebar.number_input(
    "Pesticides (tonnes)",
    min_value=float(df["pesticides_tonnes"].min()),
    max_value=float(df["pesticides_tonnes"].max()),
    value=float(df["pesticides_tonnes"].median())
)

avg_temp = st.sidebar.number_input(
    "Average Temperature (°C)",
    min_value=float(df["avg_temp"].min()),
    max_value=float(df["avg_temp"].max()),
    value=float(df["avg_temp"].median())
)

# ------------------------------
# Predict Button
# ------------------------------
if st.button("Predict Yield"):
    if model is None:
        st.stop()

    input_data = pd.DataFrame([{
        "Year": year,
        "average_rain_fall_mm_per_year": avg_rain,
        "pesticides_tonnes": pesticides,
        "avg_temp": avg_temp,
        "Area": selected_area,
        "Item": selected_item
    }])

    pred_hg_ha = model.predict(input_data)[0]
    pred_t_per_ha = pred_hg_ha / 10000.0

    st.subheader("📈 Predicted Crop Yield")
    col1, col2 = st.columns(2)
    col1.metric("Yield (hg/ha)", f"{pred_hg_ha:,.2f}")
    col2.metric("Yield (tonnes/ha)", f"{pred_t_per_ha:.3f}")

    st.subheader("📋 Input Summary")
    st.table(input_data.T.rename(columns={0: "Value"}))

    st.subheader("🧪 Climate & Pesticide Advisory")
    msgs = []

    if pesticides > df["pesticides_tonnes"].quantile(0.75):
        msgs.append("High pesticide usage — monitor soil health.")
    elif pesticides < df["pesticides_tonnes"].quantile(0.25):
        msgs.append("Low pesticide usage — check pest control.")

    if avg_temp > df["avg_temp"].quantile(0.75):
        msgs.append("High temperature — heat stress may reduce yield.")
    elif avg_temp < df["avg_temp"].quantile(0.25):
        msgs.append("Low temperature — crop growth may slow.")

    if avg_rain > df["average_rain_fall_mm_per_year"].quantile(0.75):
        msgs.append("Excess rainfall — disease/waterlogging risk.")
    elif avg_rain < df["average_rain_fall_mm_per_year"].quantile(0.25):
        msgs.append("Low rainfall — irrigation support needed.")

    if not msgs:
        msgs.append("All conditions look normal!")

    for m in msgs:
        st.markdown(f"- {m}")

st.markdown("---")
st.caption("Built with ❤️ using FAO dataset, Random Forest, and Streamlit.")
