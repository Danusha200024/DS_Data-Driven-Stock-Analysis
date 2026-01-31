import os
import streamlit as st
import pandas as pd

DATA_PATH = "data/processed_csv/stocks"

st.set_page_config(page_title="NIFTY 50 Dashboard", layout="wide")
st.title("📈 NIFTY 50 Stock Performance Dashboard")

stock_files = sorted(os.listdir(DATA_PATH))
selected_stock = st.selectbox("Select a Stock", stock_files)

df = pd.read_csv(os.path.join(DATA_PATH, selected_stock))
df["date"] = pd.to_datetime(df["date"])

st.subheader("Closing Price Trend")
st.line_chart(df.set_index("date")["close"])

st.subheader("Trading Volume")
st.bar_chart(df.set_index("date")["volume"])
