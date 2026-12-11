import requests
import time
import numpy as np
import pandas as pd
import os
import getpass

from concurrent.futures import ThreadPoolExecutor

URL = "http://localhost:8080/api/student/discover"

TOKEN = getpass.getpass("Enter JWT token: ").strip()

if TOKEN.lower().startswith("bearer "):
    TOKEN = TOKEN[7:].strip()

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

TOTAL_REQUESTS = 200
WARMUP_REQUESTS = 20
CONCURRENCY_LEVELS = [1, 10]

os.makedirs("results", exist_ok=True)


# Check API connection
def check_connection():

    print("\nChecking API connection...")

    try:
        response = requests.get(
            URL,
            headers=HEADERS,
            timeout=30
        )

        print("Status Code:", response.status_code)

        if response.status_code == 200:
            print("API connection successful.")
            return True

        print("Error Response:", response.text)
        return False

    except requests.RequestException as e:

        print("Connection Error:", str(e))
        return False


# Send API request
def send_request():

    start = time.perf_counter()

    try:

        response = requests.get(
            URL,
            headers=HEADERS,
            timeout=30
        )

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        if response.status_code != 200:
            print("Status:", response.status_code)
            print("Response:", response.text)

        return {
            "Latency_ms": elapsed,
            "Status_Code": response.status_code,
            "Success": response.status_code == 200
        }

    except requests.RequestException as e:

        print("Request Error:", str(e))

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        return {
            "Latency_ms": elapsed,
            "Status_Code": 0,
            "Success": False
        }


# Run performance test
def run_test(concurrency):

    print(f"\nConcurrency: {concurrency}")

    print("Running warmup requests...")

    with ThreadPoolExecutor(
        max_workers=concurrency
    ) as executor:

        warmup = list(executor.map(
            lambda _: send_request(),
            range(WARMUP_REQUESTS)
        ))

    if not all(r["Success"] for r in warmup):

        print("Warmup failed.")
        print("Check the error messages above.")

        return [], None

    print("Warmup successful.")
    print("Starting performance test...")

    start = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=concurrency
    ) as executor:

        results = list(executor.map(
            lambda _: send_request(),
            range(TOTAL_REQUESTS)
        ))

    total_time = time.perf_counter() - start

    successful = [
        r["Latency_ms"]
        for r in results if r["Success"]
    ]

    failed = TOTAL_REQUESTS - len(successful)

    summary = {
        "Concurrency": concurrency,

        "Total_Requests": TOTAL_REQUESTS,

        "Successful_Requests": len(successful),

        "Failed_Requests": failed,

        "Average_ms": np.mean(successful)
        if successful else None,

        "Median_ms": np.median(successful)
        if successful else None,

        "P95_ms": np.percentile(successful, 95)
        if successful else None,

        "Minimum_ms": min(successful)
        if successful else None,

        "Maximum_ms": max(successful)
        if successful else None,

        "Requests_Per_Second":
            len(successful) / total_time,

        "Success_Rate":
            len(successful) / TOTAL_REQUESTS * 100
    }

    for result in results:
        result["Concurrency"] = concurrency

    print("\nPerformance Results:")

    for key, value in summary.items():

        if isinstance(value, (float, np.floating)):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")

    return results, summary


# Main program
def main():

    if not TOKEN:
        print("JWT token is empty.")
        return

    if not check_connection():

        print("\nAPI connection failed.")
        print("Check Spring Boot, JWT and MySQL.")
        return

    all_results = []
    all_summaries = []

    for concurrency in CONCURRENCY_LEVELS:

        results, summary = run_test(concurrency)

        if summary is not None:

            all_results.extend(results)
            all_summaries.append(summary)

    if all_summaries:

        pd.DataFrame(all_results).to_csv(
            "results/api_latency_raw.csv",
            index=False
        )

        pd.DataFrame(all_summaries).to_csv(
            "results/api_performance_summary.csv",
            index=False
        )

        print("\nAPI performance testing completed.")
        print("Results saved successfully.")

    else:

        print("No valid performance results collected.")


if __name__ == "__main__":
    main()