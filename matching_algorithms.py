import random
import math


# Algorithm 1: Random Matching
def random_matching(target, students, k=5, seed=11):

    rng = random.Random(seed)

    candidates = [
        student for student in students
        if student["studentId"] != target["studentId"]
    ]

    return rng.sample(candidates, min(k, len(candidates)))


# Algorithm 2: Jaccard Similarity
def jaccard_similarity(interests_a, interests_b):

    a = set(interests_a)
    b = set(interests_b)

    intersection = a & b
    union = a | b

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


def jaccard_matching(target, students, k=5):

    results = []

    for student in students:

        if student["studentId"] == target["studentId"]:
            continue

        score = jaccard_similarity(
            target["visibleInterests"],
            student["visibleInterests"]
        )

        results.append((student, score))

    results.sort(
        key=lambda x: (-x[1], x[0]["studentId"])
    )

    return [student for student, score in results[:k]]


# Calculate Interest Weights
def calculate_interest_weights(students):

    frequency = {}
    total = len(students)

    for student in students:

        for interest in set(student["visibleInterests"]):

            frequency[interest] = (
                frequency.get(interest, 0) + 1
            )

    weights = {}

    for interest, count in frequency.items():

        weights[interest] = (
            math.log((total + 1) / (count + 1)) + 1
        )

    return weights


# Algorithm 3: Weighted Jaccard Similarity
def weighted_jaccard_similarity(
        interests_a, interests_b, weights):

    a = set(interests_a)
    b = set(interests_b)

    intersection = a & b
    union = a | b

    if not union:
        return 0.0

    numerator = sum(
        weights.get(i, 1.0) for i in intersection
    )

    denominator = sum(
        weights.get(i, 1.0) for i in union
    )

    return numerator / denominator if denominator else 0.0


def weighted_jaccard_matching(
        target, students, weights, k=5):

    results = []

    for student in students:

        if student["studentId"] == target["studentId"]:
            continue

        score = weighted_jaccard_similarity(
            target["visibleInterests"],
            student["visibleInterests"],
            weights
        )

        results.append((student, score))

    results.sort(
        key=lambda x: (-x[1], x[0]["studentId"])
    )

    return [student for student, score in results[:k]]


# Basic Testing
if __name__ == "__main__":

    a = ["Coding", "Music", "Gaming"]
    b = ["Coding", "Music", "Reading"]

    weights = {
        "Coding": 2.0,
        "Music": 1.0,
        "Gaming": 1.0,
        "Reading": 1.0
    }

    jaccard = jaccard_similarity(a, b)

    weighted = weighted_jaccard_similarity(
        a, b, weights
    )

    print("Jaccard Similarity:", round(jaccard, 4))

    print(
        "Weighted Jaccard Similarity:",
        round(weighted, 4)
    )

    assert math.isclose(jaccard, 0.5)
    assert math.isclose(weighted, 0.6)

    print("Basic tests passed successfully.")