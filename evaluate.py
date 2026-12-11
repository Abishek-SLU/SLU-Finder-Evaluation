import json
import glob
import os
import time
import pandas as pd

from matching_algorithms import (
    random_matching,
    jaccard_matching,
    weighted_jaccard_matching,
    calculate_interest_weights
)

K = 5


# Check whether a recommended student is relevant
def is_relevant(target, recommended):

    same_group = (
        target["group"] == recommended["group"]
    )

    hidden_overlap = (
        set(target["hiddenInterests"]) &
        set(recommended["hiddenInterests"])
    )

    return same_group and bool(hidden_overlap)


# Calculate Precision@5
def precision_at_k(target, recommendations):

    relevant_count = sum(
        1 for student in recommendations
        if is_relevant(target, student)
    )

    return relevant_count / K


# Evaluate one dataset
def evaluate_dataset(filename):

    with open(filename, "r") as file:
        students = json.load(file)

    name = os.path.basename(filename).replace(".json", "")
    parts = name.split("_")

    size = int(parts[1])
    noise = int(parts[3])
    seed = int(parts[5])
    distribution = parts[6]

    weights = calculate_interest_weights(students)

    precision_scores = {
        "Random": [],
        "Jaccard": [],
        "Weighted Jaccard": []
    }

    start_time = time.perf_counter()

    for index, target in enumerate(students):

        random_results = random_matching(
            target, students, K, seed + index
        )

        jaccard_results = jaccard_matching(
            target, students, K
        )

        weighted_results = weighted_jaccard_matching(
            target, students, weights, K
        )

        precision_scores["Random"].append(
            precision_at_k(target, random_results)
        )

        precision_scores["Jaccard"].append(
            precision_at_k(target, jaccard_results)
        )

        precision_scores["Weighted Jaccard"].append(
            precision_at_k(target, weighted_results)
        )

    elapsed = time.perf_counter() - start_time

    results = []

    for algorithm, scores in precision_scores.items():

        average_precision = sum(scores) / len(scores)

        results.append({
            "Dataset_Size": size,
            "Noise_Percentage": noise,
            "Seed": seed,
            "Distribution": distribution,
            "Algorithm": algorithm,
            "Precision_at_5": average_precision
        })

        print(
            f"{algorithm}: "
            f"{average_precision:.4f}"
        )

    print(f"Evaluation time: {elapsed:.2f} seconds")

    return results


# Main evaluation
def main():

    os.makedirs("results", exist_ok=True)

    files = sorted(
        glob.glob("datasets/students_*.json")
    )

    if not files:
        print("No datasets found.")
        return

    all_results = []

    for index, filename in enumerate(files, 1):

        print("\n" + "=" * 55)

        print(
            f"Evaluating {index}/{len(files)}: "
            f"{os.path.basename(filename)}"
        )

        all_results.extend(
            evaluate_dataset(filename)
        )

    df = pd.DataFrame(all_results)

    df.to_csv(
        "results/precision_results.csv",
        index=False
    )

    summary = df.groupby([
        "Dataset_Size",
        "Noise_Percentage",
        "Distribution",
        "Algorithm"
    ])["Precision_at_5"].agg(
        ["mean", "std"]
    ).reset_index()

    summary.columns = [
        "Dataset_Size",
        "Noise_Percentage",
        "Distribution",
        "Algorithm",
        "Mean_Precision_at_5",
        "Standard_Deviation"
    ]

    summary.to_csv(
        "results/precision_summary.csv",
        index=False
    )

    overall = df.groupby("Algorithm")[
        "Precision_at_5"
    ].mean().reset_index()

    overall.to_csv(
        "results/overall_precision.csv",
        index=False
    )

    print("\nOverall Results:")
    print(overall.to_string(index=False))

    print("\nTotal datasets:", len(files))
    print("Total experiment results:", len(df))
    print("Evaluation completed successfully.")


if __name__ == "__main__":
    main()