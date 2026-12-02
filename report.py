
def print_report(student):
    """Display a formatted individual student report."""

    print("\n" + "=" * 55)
    print("             STUDENT PERFORMANCE REPORT")
    print("=" * 55)

    print(f"Student Name : {student['name'].title()}")
    print(f"Roll Number  : {student['roll_no']}")

    print("-" * 55)
    print(f"{'SUBJECT':<30}{'MARKS':>12}")
    print("-" * 55)

    for subject, marks in student["marks"].items():
        print(f"{subject:<30}{marks:>12.2f}")

    print("-" * 55)

    print(f"{'Total Marks':<30}{student['total']:>12.2f}")
    print(f"{'Average':<30}{student['average']:>11.2f}%")
    print(f"{'Grade':<30}{student['grade']:>12}")
    print(f"{'Result':<30}{student['status']:>12}")

    print("=" * 55)


def print_class_summary(students):
    """Display overall class performance statistics."""

    if not students:
        print("\nNo student records available.")
        return

    total_students = len(students)

    passed_students = [
        student for student in students
        if student["status"] == "PASS"
    ]

    failed_students = [
        student for student in students
        if student["status"] == "FAIL"
    ]

    highest = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    print("\n" + "=" * 55)
    print("                  CLASS SUMMARY")
    print("=" * 55)

    print(f"Total Students : {total_students}")
    print(f"Passed         : {len(passed_students)}")
    print(f"Failed         : {len(failed_students)}")
    print(f"Class Average  : {class_average:.2f}%")

    print("-" * 55)

    print(
        f"Highest Scorer : {highest['name'].title()} "
        f"({highest['average']:.2f}%)"
    )

    print(
        f"Lowest Scorer  : {lowest['name'].title()} "
        f"({lowest['average']:.2f}%)"
    )

    print("=" * 55)
