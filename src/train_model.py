import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# load network data
df = pd.read_csv("data/network_metrics.csv")

# columns used for learning
features = [
    "latency_ms",
    "jitter_ms",
    "packet_loss_pct",
    "throughput_mbps"
]

X = df[features]

# AI model (Isolation Forest)
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# teach the computer
model.fit(X)

# save trained model
joblib.dump(model, "src/anomaly_model.pkl")

print("AI model trained and saved successfully!")
