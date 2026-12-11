import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs("graphs", exist_ok=True)

df = pd.read_csv(
    "results/api_performance_summary.csv"
)

labels = ["1 Worker", "10 Workers"]
x = np.arange(len(labels))
width = 0.25


# Graph 5: API Latency Comparison

plt.figure(figsize=(8, 5))

metrics = [
    "Average_ms",
    "Median_ms",
    "P95_ms"
]

names = ["Average", "Median", "P95"]
colors = ["#2563EB", "#16A34A", "#F59E0B"]

for i, metric in enumerate(metrics):

    bars = plt.bar(
        x + (i - 1) * width,
        df[metric],
        width,
        label=names[i],
        color=colors[i]
    )

    plt.bar_label(
        bars, fmt="%.2f", padding=3
    )

plt.xticks(x, labels)
plt.ylabel("Response Time (ms)")
plt.title("Discovery API Response Time")
plt.ylim(0, df[metrics].to_numpy().max() * 1.25)
plt.legend()
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/05_api_latency.png",
    dpi=300
)

plt.close()


# Graph 6: API Throughput

plt.figure(figsize=(8, 5))

bars = plt.bar(
    labels,
    df["Requests_Per_Second"],
    color=["#2563EB", "#16A34A"]
)

plt.bar_label(bars, fmt="%.2f", padding=5)

plt.title("Discovery API Throughput")
plt.ylabel("Requests per Second")

plt.ylim(
    0,
    df["Requests_Per_Second"].max() * 1.25
)

plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/06_api_throughput.png",
    dpi=300
)

plt.close()


print("API performance graphs generated successfully.")