import csv
from datetime import date

STUDENTS_FILE = "data/students.csv"
ATTENDANCE_FILE = "data/attendance.csv"


def add_student(student_id, name):
    with open(STUDENTS_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name])

    print("Student added successfully")


def mark_attendance(student_id, status):
    today = date.today().isoformat()

    # Find student name from students.csv
    with open(STUDENTS_FILE, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            if row[0] == str(student_id):
                name = row[1]
                break
        else:
            print("Student not found")
            return

    with open(ATTENDANCE_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, today, status])

    print("Attendance marked successfully")


# -------- TEST THE LOGIC --------

add_student(101, "John Doe")
add_student(102, "Jane Smith")

mark_attendance(101, "Present")
mark_attendance(102, "Absent")

def view_attendance_report(student_id=None):
    with open(ATTENDANCE_FILE, mode="r") as file:
        reader = csv.reader(file)
        header = next(reader)

        print("\nATTENDANCE REPORT")
        print("-" * 30)

        for row in reader:
            if student_id is None or row[0] == str(student_id):
                print(f"ID: {row[0]}, Name: {row[1]}, Date: {row[2]}, Status: {row[3]}")

print("\n--- FULL REPORT ---")
view_attendance_report()

print("\n--- REPORT FOR STUDENT 101 ---")
view_attendance_report(101)
