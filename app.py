import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

st.title("AI-Based Network Anomaly Detection Dashboard")

# Load data
df = pd.read_csv("data/network_metrics.csv")

# Load trained model
model = joblib.load("src/anomaly_model.pkl")

features = [
    "latency_ms",
    "jitter_ms",
    "packet_loss_pct",
    "throughput_mbps"
]

# Detect anomalies
df["prediction"] = model.predict(df[features])
df["status"] = df["prediction"].map({1: "Normal", -1: "Anomaly"})

# Summary
st.subheader("Network Health Summary")
summary = df["status"].value_counts()
st.write(summary)

# Scatter plot
st.subheader("Latency vs Packet Loss")

normal = df[df["status"] == "Normal"]
anomaly = df[df["status"] == "Anomaly"]

fig, ax = plt.subplots()
ax.scatter(normal["latency_ms"], normal["packet_loss_pct"], label="Normal")
ax.scatter(anomaly["latency_ms"], anomaly["packet_loss_pct"], label="Anomaly")
ax.set_xlabel("Latency (ms)")
ax.set_ylabel("Packet Loss (%)")
ax.legend()

st.pyplot(fig)

st.success("Dashboard loaded successfully")
