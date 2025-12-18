print("Detect anomalies script started...")
import pandas as pd
import joblib

# load data
df = pd.read_csv("data/network_metrics.csv")

# load trained AI model
model = joblib.load("src/anomaly_model.pkl")

features = [
    "latency_ms",
    "jitter_ms",
    "packet_loss_pct",
    "throughput_mbps"
]

# ask AI to detect anomalies
df["prediction"] = model.predict(df[features])

# convert output to readable text
df["network_status"] = df["prediction"].map({
    1: "Normal",
    -1: "Anomaly"
})

# show result summary
print("Network Status Summary:")
print(df["network_status"].value_counts())

# save results
df.to_csv("data/network_anomaly_results.csv", index=False)

print("\nResults saved to data/network_anomaly_results.csv")
