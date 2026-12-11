import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("graphs", exist_ok=True)

datasets = []

for size in [100, 500, 1000]:

    df = pd.read_csv(
        f"results/api_performance_{size}.csv"
    )

    df["Dataset_Size"] = size
    datasets.append(df)

results = pd.concat(datasets, ignore_index=True)

results.to_csv(
    "results/final_scalability_results.csv",
    index=False
)

metrics = [
    ("Median_ms", "Median Response Time (ms)",
     "07_scalability_median.png"),

    ("P95_ms", "P95 Response Time (ms)",
     "08_scalability_p95.png"),

    ("Requests_Per_Second", "Requests per Second",
     "09_scalability_throughput.png")
]

for metric, ylabel, filename in metrics:

    plt.figure(figsize=(8, 5))

    for workers in [1, 10]:

        subset = results[
            results["Concurrency"] == workers
        ].sort_values("Dataset_Size")

        plt.plot(
            subset["Dataset_Size"],
            subset[metric],
            marker="o",
            linewidth=2,
            label=f"{workers} Worker(s)"
        )

        for x, y in zip(
            subset["Dataset_Size"],
            subset[metric]
        ):
            plt.annotate(
                f"{y:.2f}",
                (x, y),
                textcoords="offset points",
                xytext=(0, 8),
                ha="center"
            )

    plt.title(f"SLU Finder - {ylabel}")
    plt.xlabel("Number of Student Profiles")
    plt.ylabel(ylabel)
    plt.xticks([100, 500, 1000])
    plt.ylim(bottom=0)
    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()

    plt.savefig(
        f"graphs/{filename}",
        dpi=300
    )

    plt.close()

print("Scalability graphs generated successfully.")
print(results.to_string(index=False))