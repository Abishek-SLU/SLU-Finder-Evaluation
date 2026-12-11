
# SLU Finder - Evaluation

## Project Overview

This repository contains the matching algorithm
evaluation and API performance experiments for
the SLU Finder student networking application.

The main objective is to evaluate recommendation
accuracy, scalability and API response time under
different workloads.

Developer: Abishek Arivudainambi

University: Saint Louis University

Course: CSCI 5360 - Web Technologies

Semester: Fall 2026

## Technologies Used

- Python 3.12
- NumPy
- Pandas
- Matplotlib
- Requests
- MySQL Connector
- MySQL
- Spring Boot REST API

## Project Structure

```text
SLU-Finder-Evaluation/
├── datasets/
├── graphs/
├── results/
├── generate_dataset.py
├── matching_algorithms.py
├── evaluate.py
├── generate_graphs.py
├── seed_benchmark.py
├── benchmark_schema.sql
├── api_performance.py
├── generate_api_graphs.py
├── generate_scalability_graphs.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Evaluation Objectives

- Compare different student matching algorithms.
- Measure recommendation accuracy using Precision@5.
- Evaluate the effect of dataset size.
- Evaluate the effect of interest noise.
- Compare different interest distributions.
- Measure API latency and throughput.
- Evaluate scalability under concurrent requests.

## Matching Algorithms

Three algorithms are compared:

1. Random recommendation
2. Standard Jaccard similarity
3. Weighted Jaccard similarity

Standard Jaccard calculates similarity using the
number of shared interests divided by the total
number of unique interests.

Weighted Jaccard assigns higher importance to
less common interests.

Interest weight:

w(t) = 1 + ln((N + 1) / (df(t) + 1))

Where:

- N is the total number of profiles.
- df(t) is the number of profiles containing interest t.

## Experimental Setup

| Parameter | Values |
|---|---|
| Dataset sizes | 100, 500, 1000 |
| Random seeds | 11, 23, 37, 51, 73 |
| Interest catalog | 30 interests |
| Noise levels | 10%, 30% |
| Interest distribution | Uniform, Skewed |
| Total datasets | 60 |
| Evaluation metric | Precision@5 |

All generated student profiles are synthetic.
No actual student data is required for the
matching evaluation.

## Installation

Clone the repository:

```bash
git clone https://github.com/Abishek-SLU/SLU-Finder-Evaluation.git

cd SLU-Finder-Evaluation
```

Create a Python virtual environment:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Matching Evaluation

Generate the synthetic datasets:

```bash
python generate_dataset.py
```

Evaluate the matching algorithms:

```bash
python evaluate.py
```

Generate recommendation evaluation graphs:

```bash
python generate_graphs.py
```

The generated datasets, CSV files and graphs are
stored in their corresponding directories.

## Recommendation Results

| Algorithm | Average Precision@5 |
|---|---:|
| Random | 2.637% |
| Standard Jaccard | 14.995% |
| Weighted Jaccard | 14.833% |

Both Jaccard methods performed better than
random recommendation.

Weighted Jaccard achieved approximately 5.62
times the precision of random recommendation.

However, standard Jaccard performed slightly
better than Weighted Jaccard in the overall
synthetic evaluation.

The results do not establish that Weighted
Jaccard is more accurate than standard Jaccard.

## Overall Precision Graph

![Overall Precision](graphs/01_overall_precision.png)

## Dataset Size Comparison

![Dataset Size](graphs/02_dataset_size_comparison.png)

## Noise Comparison

![Noise Comparison](graphs/03_noise_comparison.png)

## Interest Distribution Comparison

![Distribution Comparison](graphs/04_distribution_comparison.png)

## API Performance Evaluation

The student discovery endpoint was evaluated:

GET /api/student/discover

The API performance experiment uses different
numbers of student profiles and concurrent requests.

| Parameter | Values |
|---|---|
| Student profiles | 100, 500, 1000 |
| Concurrent requests | 1, 10 |
| Warm-up requests | 20 per configuration |
| Measured requests | 200 per configuration |
| Total measured requests | 1200 |
| P95 latency target | 500 ms |

## Benchmark Database Setup

Create a separate MySQL benchmark database:

```sql
CREATE DATABASE slu_finder_benchmark;
```

Import the benchmark schema:

```bash
mysql -u root -p slu_finder_benchmark < benchmark_schema.sql
```

Configure seed_benchmark.py to use the benchmark
database and your local database credentials.

Do not use the production database for synthetic
benchmark data generation.

Run the benchmark seeding script:

```bash
python seed_benchmark.py
```

Select the required dataset size using the
configuration provided in the script.

## Run API Benchmark

Start the Spring Boot backend connected to the
benchmark database.

Obtain a valid JWT access token from a benchmark
student account.

Run:

```bash
python api_performance.py
```

Provide the required API configuration and
authentication token.

Do not commit authentication tokens or database
credentials to GitHub.

Repeat the experiment for each dataset size and
preserve the corresponding CSV results.

## API Scalability Results

| Profiles | Concurrency | P95 latency |
|---:|---:|---:|
| 100 | 1 | 37.97 ms |
| 100 | 10 | 36.48 ms |
| 500 | 1 | 37.69 ms |
| 500 | 10 | 38.76 ms |
| 1000 | 1 | 40.93 ms |
| 1000 | 10 | 71.96 ms |

All measured requests were successful in the
final local benchmark experiments.

The highest observed P95 latency was 71.96 ms,
which was below the target of 500 ms.

These results represent local benchmark
experiments, not production load testing.

## Scalability Graphs

### Median API Latency

![Median Latency](graphs/07_scalability_median.png)

### P95 API Latency

![P95 Latency](graphs/08_scalability_p95.png)

### API Throughput

![Throughput](graphs/09_scalability_throughput.png)

## Generate Performance Graphs

```bash
python generate_api_graphs.py
python generate_scalability_graphs.py
```

The final scalability experiment results are
available in:

results/final_scalability_results.csv

The earlier API performance graphs are retained
as preliminary experimental evidence.

## Limitations

- Student datasets are synthetic.
- Real student preferences were not evaluated.
- API performance depends on hardware and
  database configuration.
- Local benchmarks do not represent every
  production deployment condition.
- Weighted Jaccard did not outperform standard
  Jaccard in the overall precision comparison.

## Future Work

- Evaluate the algorithm with consenting users.
- Compare additional recommendation algorithms.
- Test larger student datasets.
- Conduct controlled production performance tests.
- Evaluate database query optimization.

## Related Repositories

Backend:

https://github.com/Abishek-SLU/slu_finder_api

Frontend:

https://github.com/Abishek-SLU/slu_finder

Live Application:

https://slufinder.vercel.app

## Author

Abishek Arivudainambi

MS in Computer Science

Saint Louis University

Fall 2026
