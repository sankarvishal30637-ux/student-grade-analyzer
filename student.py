
from analyzer import validate_mark, evaluate_student

SUBJECTS = [
    "Mathematics",
    "Physics",
    "Computer Science",
    "English",
    "Chemistry"
]


def get_student_details():
    """Collect student name and roll number."""

    print("\n===== STUDENT DETAILS =====")

    while True:
        name = input("Enter student name: ").strip()

        if name:
            break

        print("Name cannot be empty. Try again.")

    while True:
        roll_no = input("Enter roll number: ").strip()

        if roll_no:
            break

        print("Roll number cannot be empty. Try again.")

    return name, roll_no


def get_student_marks():
    """Collect and validate marks for all subjects."""

    marks = {}

    print("\n===== ENTER SUBJECT MARKS =====")

    for subject in SUBJECTS:

        while True:
            raw = input(f"Enter {subject} marks (0-100): ")

            score = validate_mark(raw)

            if score is not None:
                marks[subject] = score
                break

            print("Invalid marks! Enter a number between 0 and 100.")

    return marks


def create_student():
    """Create and evaluate a student record."""

    name, roll_no = get_student_details()

    marks = get_student_marks()

    student = evaluate_student(name, roll_no, marks)

    return student
