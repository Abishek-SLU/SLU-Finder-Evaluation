import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("graphs", exist_ok=True)

df = pd.read_csv("results/precision_results.csv")

algorithms = ["Random", "Jaccard", "Weighted Jaccard"]

colors = ["#94A3B8", "#2563EB", "#16A34A"]


# Graph 1: Overall Precision@5

overall = df.groupby("Algorithm")[
    "Precision_at_5"
].mean().reindex(algorithms)

plt.figure(figsize=(8, 5))

bars = plt.bar(
    algorithms,
    overall.values * 100,
    color=colors
)

plt.bar_label(bars, fmt="%.2f%%", padding=5)

plt.title("Overall Matching Algorithm Comparison")
plt.ylabel("Precision@5 (%)")
plt.xlabel("Matching Algorithm")
plt.ylim(0, max(overall.values * 100) * 1.25 + 1)
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/01_overall_precision.png",
    dpi=300
)
plt.close()


# Graph 2: Impact of Dataset Size

size_results = df.groupby([
    "Dataset_Size", "Algorithm"
])["Precision_at_5"].mean().unstack()

plt.figure(figsize=(8, 5))

for algorithm, color in zip(algorithms, colors):

    plt.plot(
        size_results.index,
        size_results[algorithm] * 100,
        marker="o",
        linewidth=2,
        label=algorithm,
        color=color
    )

plt.title("Impact of Dataset Size on Matching Quality")
plt.xlabel("Number of Student Profiles")
plt.ylabel("Precision@5 (%)")
plt.xticks([100, 500, 1000])
plt.ylim(bottom=0)
plt.legend()
plt.grid(alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/02_dataset_size_comparison.png",
    dpi=300
)
plt.close()


# Graph 3: Impact of Noise

noise_results = df.groupby([
    "Noise_Percentage", "Algorithm"
])["Precision_at_5"].mean().unstack()

x = np.arange(len(noise_results.index))
width = 0.25

plt.figure(figsize=(8, 5))

for i, algorithm in enumerate(algorithms):

    bars = plt.bar(
        x + (i - 1) * width,
        noise_results[algorithm] * 100,
        width,
        label=algorithm,
        color=colors[i]
    )

    plt.bar_label(bars, fmt="%.1f", padding=3)

plt.xticks(x, ["10% Noise", "30% Noise"])
plt.title("Impact of Noise on Matching Quality")
plt.ylabel("Precision@5 (%)")
plt.ylim(
    0,
    noise_results.to_numpy().max() * 125 + 1
)
plt.legend()
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/03_noise_comparison.png",
    dpi=300
)
plt.close()


# Graph 4: Student Group Distribution

distribution_results = df.groupby([
    "Distribution", "Algorithm"
])["Precision_at_5"].mean().unstack()

distribution_results = distribution_results.reindex(
    ["uniform", "skewed"]
)

x = np.arange(len(distribution_results.index))

plt.figure(figsize=(8, 5))

for i, algorithm in enumerate(algorithms):

    bars = plt.bar(
        x + (i - 1) * width,
        distribution_results[algorithm] * 100,
        width,
        label=algorithm,
        color=colors[i]
    )

    plt.bar_label(bars, fmt="%.1f", padding=3)

plt.xticks(x, ["Uniform", "Skewed"])
plt.title("Impact of Student Group Distribution")
plt.ylabel("Precision@5 (%)")
plt.ylim(
    0,
    distribution_results.to_numpy().max() * 125 + 1
)
plt.legend()
plt.grid(axis="y", alpha=0.2)
plt.tight_layout()

plt.savefig(
    "graphs/04_distribution_comparison.png",
    dpi=300
)
plt.close()


print("All four graphs generated successfully.")

print("\nOverall Precision@5 Results:")
print((overall * 100).round(2).to_string())