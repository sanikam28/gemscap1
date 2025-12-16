# app.py
import time
import streamlit as st

from ingest import stream_tick
from storage import TickStore
from analytics import zscore, adf_test
from alerts import check_zscore

# -----------------------------
# Streamlit Config
# -----------------------------
st.set_page_config(
    page_title="Real-Time Quant Analytics Dashboard",
    layout="wide"
)

st.title("Real-Time Quant Analytics Dashboard")

# -----------------------------
# Session State
# -----------------------------
if "store" not in st.session_state:
    st.session_state.store = TickStore()

if "running" not in st.session_state:
    st.session_state.running = False

# -----------------------------
# Controls
# -----------------------------
symbol = st.selectbox("Symbol", ["btcusdt", "ethusdt"])
timeframe = st.selectbox("Timeframe", ["1s", "5s", "10s"])
z_thresh = st.slider("Z-Score Alert", 1.0, 4.0, 2.0)

col1, col2 = st.columns(2)

with col1:
    if st.button("Start Streaming"):
        st.session_state.running = True

with col2:
    if st.button("Stop Streaming"):
        st.session_state.running = False

# -----------------------------
# Streaming Logic
# -----------------------------
if st.session_state.running:
    tick = stream_tick(symbol)
    st.session_state.store.add_tick(tick)

    df = st.session_state.store.resample(symbol, timeframe)

    if len(df) > 10:
        df["z"] = zscore(df["price"])

        st.subheader("Price")
        st.line_chart(df["price"])

        st.subheader("Z-Score")
        st.line_chart(df["z"])

        latest_z = df["z"].iloc[-1]

        if check_zscore(latest_z, z_thresh):
            st.warning(f"🚨 Z-Score Alert: {latest_z:.2f}")

        st.write("ADF p-value:", adf_test(df["price"]))

        st.download_button(
            "Download CSV",
            df.to_csv().encode(),
            file_name=f"{symbol}_{timeframe}.csv"
        )

    time.sleep(1)
    st.rerun()
