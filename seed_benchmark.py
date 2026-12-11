import mysql.connector
import uuid
import json
import bcrypt
import getpass

DATABASE = "slu_finder_benchmark"

size = int(input("Number of students (100/500/1000): "))

if size not in [100, 500, 1000]:
    raise ValueError("Invalid dataset size")

db_password = getpass.getpass("MySQL root password: ")

test_password = getpass.getpass(
    "Create benchmark student login password: "
)

if not test_password:
    raise ValueError("Password cannot be empty")

hashed_password = bcrypt.hashpw(
    test_password.encode(),
    bcrypt.gensalt(rounds=12)
).decode()

connection = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password=db_password,
    database=DATABASE
)

cursor = connection.cursor()


def new_uuid():
    return str(uuid.uuid4())


try:

    # Safety check
    cursor.execute("SELECT DATABASE()")

    if cursor.fetchone()[0] != DATABASE:
        raise RuntimeError("Incorrect database selected")

    filename = (
        f"datasets/students_{size}"
        "_noise_10_seed_11_uniform.json"
    )

    with open(filename, "r") as file:
        students = json.load(file)

    if len(students) != size:
        raise ValueError("Incorrect dataset size")

    # Remove previous benchmark data only
    tables = [
        "tb_messages",
        "tb_conversations",
        "tb_friend_requests",
        "tb_student_blocks",
        "tb_student_reports",
        "tb_student_interests",
        "tb_student_profile",
        "tb_otp_register",
        "tb_users",
        "tb_interests",
        "tb_roles"
    ]

    for table in tables:
        cursor.execute(f"DELETE FROM {table}")

    print("Previous benchmark data cleared.")

    # Create student role
    role_id = new_uuid()

    cursor.execute("""
        INSERT INTO tb_roles
        (id, role_name, role_description, status)
        VALUES (%s, %s, %s, %s)
    """, (
        role_id,
        "STUDENT",
        "SLU Finder Benchmark Student",
        "ACTIVE"
    ))

    # Create interests
    all_interests = sorted({
        interest
        for student in students
        for interest in student["interests"]
    })

    interest_ids = {}

    for interest in all_interests:

        interest_id = new_uuid()
        interest_ids[interest] = interest_id

        cursor.execute("""
            INSERT INTO tb_interests
            (id, name, category)
            VALUES (%s, %s, %s)
        """, (
            interest_id,
            interest,
            "Benchmark"
        ))

    print("Interests created:", len(interest_ids))

    users = []
    profiles = []
    student_interests = []

    for index, student in enumerate(students, 1):

        user_id = new_uuid()

        username = f"benchmark_student_{index:04d}"

        users.append((
            user_id,
            username,
            hashed_password,
            f"Benchmark Student {index}",
            f"{username}@example.invalid",
            role_id,
            0,
            "BENCHMARK",
            "BENCHMARK",
            "ACTIVE"
        ))

        profiles.append((
            new_uuid(),
            user_id,
            "Synthetic profile for scalability testing",
            "Master of Science",
            "Graduate",
            student["group"],
            1
        ))

        for interest in student["interests"]:

            student_interests.append((
                new_uuid(),
                user_id,
                interest_ids[interest]
            ))

    # Insert users
    cursor.executemany("""
        INSERT INTO tb_users (
            id,
            user_name,
            password,
            full_name,
            email,
            role_id,
            change_password,
            created_by,
            modified_by,
            status
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """, users)

    print("Users inserted:", len(users))

    # Insert profiles
    cursor.executemany("""
        INSERT INTO tb_student_profile (
            id,
            user_id,
            bio,
            program,
            academic_year,
            major,
            profile_visible
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, profiles)

    print("Profiles inserted:", len(profiles))

    # Insert student interests
    cursor.executemany("""
        INSERT INTO tb_student_interests (
            id,
            user_id,
            interest_id
        )
        VALUES (%s, %s, %s)
    """, student_interests)

    print("Student interests inserted:",
          len(student_interests))

    connection.commit()

    print("\nBenchmark database ready.")
    print("Total students:", size)
    print("Login username: benchmark_student_0001")
    print("Use the benchmark password you entered.")

except Exception as error:

    connection.rollback()
    print("Error:", error)

finally:

    cursor.close()
    connection.close()