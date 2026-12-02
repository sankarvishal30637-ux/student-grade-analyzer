
from student import get_student_details, get_student_marks
from analyzer import evaluate_student
from report import print_report, print_class_summary
from storage import save_student, load_students


def main():

    students = load_students()

    print("\n======================================")
    print("       STUDENT GRADE ANALYZER")
    print("======================================")

    print(f"Previously saved students: {len(students)}")

    while True:

        name, roll_no = get_student_details()

        # Check duplicate before asking for marks
        if any(s["roll_no"] == roll_no for s in students):
            print("\nError: Roll number already exists!")
            print("Please enter another student.")
            continue

        marks = get_student_marks()

        student = evaluate_student(name, roll_no, marks)

        students.append(student)

        save_student(student)

        print("\nStudent record saved successfully!")

        print_report(student)

        choice = input(
            "\nAdd another student? (yes/no): "
        ).strip().lower()

        if choice != "yes":
            break

    print_class_summary(students)


if __name__ == "__main__":
    main()
