def get_valid_int(prompt: str, min_value: int = 0) -> int: 
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
            if value < min_value:
                print(f"Please enter a number greater than or equal to {min_value}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main() -> None:
    student_name = input("Enter student name: ").strip().title()
    if not student_name:
        student_name = "Unknown Student"

    course_name = input("Enter student's course: ").strip().title()
    if not course_name:
        course_name = "Not Specified"

    total_classes = get_valid_int("Enter total classes held: ", min_value=0)

    if total_classes == 0:
        print("\n--- Attendance Report ---")
        print(f"Student Name: {student_name}")
        print(f"Course: {course_name}")
        print("Attendance: 0.00%")
        print("Status: Not allowed for exam (no classes held)")
        return

    while True:
        attended_classes = get_valid_int("Enter classes attended: ", min_value=0)
        if attended_classes <= total_classes:
            break
        print(f"Attended classes cannot exceed total classes ({total_classes}).")

    attendance_percentage = (attended_classes / total_classes) * 100

    if attendance_percentage >= 75:
        eligibility_status = "Allowed for exam"
    else:
        eligibility_status = "Not allowed for exam"

    print("\n--- Attendance Report ---")
    print(f"Student Name: {student_name}")
    print(f"Course: {course_name}")
    print(f"Attendance: {attendance_percentage:.2f}%")
    print(f"Status: {eligibility_status}")


if __name__ == "__main__":
    main()
