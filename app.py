import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AquaGuard AI",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Aqua Save 2.0")
st.subheader("Environmental Monitoring System — Kazakhstan")

st.markdown("---")

col1, col2, col3 = st.columns(3)

col1.metric("Monitoring Stations", "0")
col2.metric("Active Alerts", "0")
col3.metric("Data Sources", "0")

st.markdown("## River Monitoring")

river = st.selectbox(
    "Select a river",
    ["Ili River", "Irtysh River", "Syr Darya River"]
)

st.info("Waiting for real sensor data...")

st.markdown("## Monitoring Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🛰️ Satellite Monitoring")
    st.write("Satellite imagery and environmental changes.")

with col2:
    st.markdown("### 🔬 Sensor Monitoring")
    st.write("Water temperature, pH, turbidity and conductivity.")

st.markdown("---")
st.caption("AquaGuard AI | Research Project 2027")
