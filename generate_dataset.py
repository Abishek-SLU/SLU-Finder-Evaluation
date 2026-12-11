import random
import json
import os

DATASET_SIZES = [100, 500, 1000]
NOISE_LEVELS = [0.1, 0.3]
SEEDS = [11, 23, 37, 51, 73]

INTERESTS = [
    "Coding", "Gaming", "Music", "Reading", "Travel",
    "Photography", "Cooking", "Cricket", "Football",
    "Basketball", "Swimming", "Fitness", "Yoga",
    "Dancing", "Drawing", "Movies", "AI",
    "Machine Learning", "Cybersecurity", "Web Development",
    "Cloud Computing", "Robotics", "Data Science",
    "Volunteering", "Hiking", "Chess", "Singing",
    "Design", "Entrepreneurship", "Writing"
]

GROUPS = {
    "Technology": INTERESTS[16:23] + ["Coding"],
    "Sports": INTERESTS[7:13] + ["Hiking"],
    "Arts": ["Music", "Photography", "Dancing",
             "Drawing", "Singing", "Design", "Writing"],
    "Lifestyle": ["Reading", "Travel", "Cooking",
                  "Movies", "Volunteering", "Gaming",
                  "Chess", "Entrepreneurship"]
}


def generate_students(size, noise, seed, distribution):

    rng = random.Random(seed)
    students = []

    group_names = list(GROUPS.keys())

    weights = (
        [1, 1, 1, 1] if distribution == "uniform"
        else [5, 3, 1, 1]
    )

    for i in range(size):

        group = rng.choices(
            group_names, weights=weights, k=1
        )[0]

        count = rng.randint(3, 8)
        interests = set()

        while len(interests) < count:

            if rng.random() < noise:
                interest = rng.choice(INTERESTS)
            else:
                interest = rng.choice(GROUPS[group])

            interests.add(interest)

        interests = sorted(interests)
        rng.shuffle(interests)

        holdout_count = max(1, int(len(interests) * 0.2))

        students.append({
            "studentId": f"student_{i + 1:04d}",
            "group": group,
            "interests": interests,
            "visibleInterests": interests[holdout_count:],
            "hiddenInterests": interests[:holdout_count]
        })

    return students


os.makedirs("datasets", exist_ok=True)

total = 0

for size in DATASET_SIZES:
    for noise in NOISE_LEVELS:
        for seed in SEEDS:
            for distribution in ["uniform", "skewed"]:

                students = generate_students(
                    size, noise, seed, distribution
                )

                filename = (
                    f"datasets/students_{size}"
                    f"_noise_{int(noise * 100)}"
                    f"_seed_{seed}_{distribution}.json"
                )

                with open(filename, "w") as file:
                    json.dump(students, file, indent=4)

                print(f"Generated: {filename}")
                total += 1

print(f"\nTotal datasets generated: {total}")