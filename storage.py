
import csv
import json
import os

FILE_PATH = "data/students.csv"

FIELDS = [
    "name",
    "roll_no",
    "marks",
    "total",
    "average",
    "grade",
    "status"
]


def save_student(student):
    """Save a student record into CSV."""

    os.makedirs("data", exist_ok=True)

    file_exists = (
        os.path.exists(FILE_PATH)
        and os.path.getsize(FILE_PATH) > 0
    )

    with open(FILE_PATH, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "name": student["name"],
            "roll_no": student["roll_no"],
            "marks": json.dumps(student["marks"]),
            "total": student["total"],
            "average": student["average"],
            "grade": student["grade"],
            "status": student["status"]
        })


def load_students():
    """Load all saved student records from CSV."""

    students = []

    if not os.path.exists(FILE_PATH):
        return students

    with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["marks"] = json.loads(row["marks"])
            row["total"] = float(row["total"])
            row["average"] = float(row["average"])

            students.append(row)

    return students
