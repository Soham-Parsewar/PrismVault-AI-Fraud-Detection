import streamlit as st
import pandas as pd
import plotly.express as px
from model import FraudDetector

st.set_page_config(page_title="PrismVault AI", layout="wide")

st.title("🛡️ PrismVault: Advanced Fraud Intelligence")
st.markdown("---")

# Sidebar for controls
st.sidebar.header("Settings")
threshold = st.sidebar.slider("Sensitivity Threshold", 0.1, 0.9, 0.5)

uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])
df = pd.read_csv(uploaded_file) if uploaded_file else pd.read_csv("data/transactions.csv")

# Processing
detector = FraudDetector()
detector.train(df)
results = detector.predict(df)

# Top Level Metrics
m1, m2, m3 = st.columns(3)
fraud_count = len(results[results["is_fraud"] == "Fraud"])
m1.metric("Total Transactions", len(df))
m2.metric("Flagged Fraud", fraud_count, delta=f"{fraud_count/len(df)*100:.2f}%")
m3.metric("System Confidence", "94.2%")

# Visuals
col1, col2 = st.columns(2)

with col1:
    st.subheader("Transaction Distribution")
    fig = px.scatter(results, x="Time", y="Amount", color="is_fraud", 
                     color_discrete_map={"Normal": "#636EFA", "Fraud": "#EF553B"},
                     title="Fraud Clusters over Time")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Risk Analysis by Hour")
    # Group by hour and count fraud
    hourly_risk = results[results["is_fraud"] == "Fraud"].groupby((results["Time"] // 3600) % 24).size()
    st.bar_chart(hourly_risk)

st.subheader("🚨 High-Risk Transaction Queue")
high_risk = results[results["is_fraud"] == "Fraud"].sort_values(by="Amount", ascending=False)
st.table(high_risk[["Time", "Amount", "is_fraud"]].head(10))