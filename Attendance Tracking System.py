
# PROG103 - Principles of Structured Programming
# Assignment 1: Attendance Tracking System (ATS)
# Limkokwing University of Creative Technology - Sierra Leone

#    CONSTANTS
SCHOOL_NAME = "Limkokwing University - Sierra Leone"
TOTAL_CLASSES = 20          # Total number of classes held
MIN_ATTENDANCE = 75         # Minimum attendance percentage required (%)

#  GLOBAL LIST
students = []   # List to store all student attendance records

#  FUNCTION 1: Add a student
def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter student name     : ").strip()
    student_id = input("Enter student ID       : ").strip()

    if not name or not student_id:
        print("ERROR: Name and ID cannot be empty.")
        return

    # Check for duplicate student ID
    for s in students:
        if s["id"] == student_id:
            print(f"ERROR: Student ID '{student_id}' already exists.")
            return

    # Collect number of classes attended
    while True:
        try:
            attended = int(input(f"Enter classes attended (0-{TOTAL_CLASSES}): "))
            if 0 <= attended <= TOTAL_CLASSES:
                break
            else:
                print(f"  Value must be between 0 and {TOTAL_CLASSES}.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")

    # Calculate attendance percentage and status
    percentage = calculate_percentage(attended, TOTAL_CLASSES)
    status = get_attendance_status(percentage)
    remark = get_remark(percentage)

    # Build student record
    student = {
        "name"       : name,
        "id"         : student_id,
        "attended"   : attended,
        "absent"     : TOTAL_CLASSES - attended,
        "percentage" : percentage,
        "status"     : status,
        "remark"     : remark
    }

    students.append(student)
    print(f"\n  Student '{name}' added!")
    print(f"  Attendance: {attended}/{TOTAL_CLASSES} = {percentage:.1f}%  |  Status: {status}  |  {remark}")


#   FUNCTION 2: Calculate attendance percentage
def calculate_percentage(attended, total):
    if total == 0:
        return 0.0
    return (attended / total) * 100

#  FUNCTION 3: Get attendance status
def get_attendance_status(percentage):
    if percentage >= MIN_ATTENDANCE:
        return "ELIGIBLE"
    else:
        return "NOT ELIGIBLE"

#  FUNCTION 4: Get remark based on percentage
def get_remark(percentage):
    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Satisfactory"
    elif percentage >= 60:
        return "Below Requirement"
    elif percentage >= 40:
        return "Poor"
    else:
        return "Critical - At Risk"


# FUNCTION 5: View all students
def view_all_students():
    print("\n--- All Attendance Records ---")

    if not students:
        print("No student records found. Please add students first.")
        return

    print(f"\n{'No.':<5} {'Name':<22} {'ID':<12} {'Present':<10} {'Absent':<8} {'%':<8} {'Status':<14} {'Remark'}")
    print("-" * 95)

    for i, s in enumerate(students, start=1):
        print(f"{i:<5} {s['name']:<22} {s['id']:<12} "
              f"{s['attended']:<10} {s['absent']:<8} "
              f"{s['percentage']:<8.1f} {s['status']:<14} {s['remark']}")

    print("-" * 95)
    print(f"  Total Records: {len(students)}")


#  FUNCTION 6: Mark attendance for existing student
def mark_attendance():
    print("\n--- Mark / Update Attendance ---")
    student_id = input("Enter student ID: ").strip()
    found = False

    for s in students:
        if s["id"] == student_id:
            found = True
            print(f"\n  Student: {s['name']}  |  Current: {s['attended']}/{TOTAL_CLASSES} classes")
            print("  Enter '1' for Present or '0' for Absent:")

            while True:
                try:
                    mark = int(input("  Mark (1=Present / 0=Absent): "))
                    if mark in [0, 1]:
                        break
                    else:
                        print("  Please enter 1 or 0 only.")
                except ValueError:
                    print("  Invalid input.")

            if mark == 1:
                if s["attended"] < TOTAL_CLASSES:
                    s["attended"] += 1
                    s["absent"] = TOTAL_CLASSES - s["attended"]
                    print("  Marked as PRESENT.")
                else:
                    print("  Maximum classes already reached.")
            else:
                if s["absent"] < TOTAL_CLASSES:
                    s["absent"] += 1
                    s["attended"] = TOTAL_CLASSES - s["absent"]
                    print("  Marked as ABSENT.")
                else:
                    print("  Already absent for all classes.")

            # Recalculate after update
            s["percentage"] = calculate_percentage(s["attended"], TOTAL_CLASSES)
            s["status"]     = get_attendance_status(s["percentage"])
            s["remark"]     = get_remark(s["percentage"])

            print(f"  Updated: {s['attended']}/{TOTAL_CLASSES} = {s['percentage']:.1f}%  |  {s['status']}")
            break

    if not found:
        print(f"  Student with ID '{student_id}' not found.")


#  FUNCTION 7: Search student
def search_student():
    print("\n--- Search Student ---")
    student_id = input("Enter student ID to search: ").strip()

    for s in students:
        if s["id"] == student_id:
            print(f"\n  {'='*45}")
            print(f"  Name              : {s['name']}")
            print(f"  Student ID        : {s['id']}")
            print(f"  Classes Present   : {s['attended']}")
            print(f"  Classes Absent    : {s['absent']}")
            print(f"  Total Classes     : {TOTAL_CLASSES}")
            print(f"  Attendance %      : {s['percentage']:.1f}%")
            print(f"  Status            : {s['status']}")
            print(f"  Remark            : {s['remark']}")
            print(f"  {'='*45}")
            return

    print(f"  Student with ID '{student_id}' not found.")


# FUNCTION 8: Class attendance summary
def class_summary():
    print("\n--- Class Attendance Summary ---")

    if not students:
        print("No records found.")
        return

    total_students = len(students)
    eligible       = sum(1 for s in students if s["status"] == "ELIGIBLE")
    not_eligible   = total_students - eligible
    avg_attendance = sum(s["percentage"] for s in students) / total_students

    # Find best and worst attendance
    best    = max(students, key=lambda s: s["percentage"])
    worst   = min(students, key=lambda s: s["percentage"])

    print(f"\n  School             : {SCHOOL_NAME}")
    print(f"  Total Classes Held : {TOTAL_CLASSES}")
    print(f"  Min Requirement    : {MIN_ATTENDANCE}%")
    print(f"  Total Students     : {total_students}")
    print(f"  Eligible           : {eligible}")
    print(f"  Not Eligible       : {not_eligible}")
    print(f"  Class Average      : {avg_attendance:.1f}%")
    print(f"  Best Attendance    : {best['name']} ({best['percentage']:.1f}%)")
    print(f"  Worst Attendance   : {worst['name']} ({worst['percentage']:.1f}%)")

    # Remark breakdown
    print("\n  Remark Breakdown:")
    remark_labels = ["Excellent", "Satisfactory", "Below Requirement", "Poor", "Critical - At Risk"]
    for label in remark_labels:
        count = sum(1 for s in students if s["remark"] == label)
        bar = "#" * count
        print(f"    {label:<22}: {bar} ({count})")


#  FUNCTION 9: Delete a student
def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter student ID to delete: ").strip()

    for i, s in enumerate(students):
        if s["id"] == student_id:
            confirm = input(f"  Delete record for '{s['name']}'? (yes/no): ").strip().lower()
            if confirm == "yes":
                students.pop(i)
                print(f"  Record for '{s['name']}' deleted successfully.")
            else:
                print("  Deletion cancelled.")
            return

    print(f"  Student with ID '{student_id}' not found.")


#  MAIN MENU
def main():
    print("\n" + "=" * 55)
    print(f"   {SCHOOL_NAME}")
    print("   Attendance Tracking System  (ATS)")
    print("=" * 55)

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add New Student")
        print("2. Mark / Update Attendance")
        print("3. View All Students")
        print("4. Search Student by ID")
        print("5. Class Attendance Summary")
        print("6. Delete Student")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            search_student()
        elif choice == "5":
            class_summary()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            print("\nThank you for using ATS. Goodbye!")
            break
        else:
            print("  Invalid choice. Please enter a number between 1 and 7.")


#  PROGRAM ENTRY POINT
if __name__ == "__main__":
    main()
