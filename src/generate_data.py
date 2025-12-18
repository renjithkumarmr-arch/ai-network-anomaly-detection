import pandas as pd
import numpy as np

np.random.seed(42)

records = 500

data = {
    "latency_ms": np.random.normal(40, 5, records),
    "jitter_ms": np.random.normal(5, 1, records),
    "packet_loss_pct": np.random.normal(0.2, 0.05, records),
    "throughput_mbps": np.random.normal(100, 10, records)
}

df = pd.DataFrame(data)

# create some bad network behavior
bad_rows = np.random.choice(df.index, size=25, replace=False)
df.loc[bad_rows, "latency_ms"] *= 3
df.loc[bad_rows, "packet_loss_pct"] *= 5
df.loc[bad_rows, "jitter_ms"] *= 4
df.loc[bad_rows, "throughput_mbps"] *= 0.3

df.to_csv("data/network_metrics.csv", index=False)

print("Data created successfully!")
