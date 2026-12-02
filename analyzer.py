
def validate_mark(value):
    """Validate that marks are numeric and between 0 and 100."""
    try:
        mark = float(value)

        if 0 <= mark <= 100:
            return mark

        return None

    except (ValueError, TypeError):
        return None


def calculate_metrics(marks_dict):
    """Calculate total and average marks."""

    if not marks_dict:
        return 0, 0.0

    total = sum(marks_dict.values())
    average = total / len(marks_dict)

    return total, average


def determine_pass_fail(marks_dict, pass_mark=40):
    """Check whether the student passed every subject."""

    if not marks_dict:
        return False

    for mark in marks_dict.values():
        if mark < pass_mark:
            return False

    return True


def assign_grade(average, passed):
    """Assign a letter grade based on average marks."""

    if not passed:
        return "F"

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def evaluate_student(name, roll_no, marks):
    """Evaluate student academic performance."""

    total, average = calculate_metrics(marks)

    passed = determine_pass_fail(marks)

    grade = assign_grade(average, passed)

    status = "PASS" if passed else "FAIL"

    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "average": round(average, 2),
        "grade": grade,
        "status": status
    }
