
import json
import os

FILE = "students.json"
BACKUP_FILE = "students_backup.json"

# Load saved student records
def load_records():
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            records = json.load(f)

            if not isinstance(records, dict):
                print("Warning: Invalid student data format.")
                return {}

            return records

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        print("Warning: Student file is corrupted.")
        return {}

# Save student records
def save_records():
    try:
        # Create backup before overwriting existing file
        if os.path.exists(FILE):
            with open(FILE, "r", encoding="utf-8") as f:
                old_data = f.read()

            with open(BACKUP_FILE, "w", encoding="utf-8") as f:
                f.write(old_data)

        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=4)

        return True

    except OSError as e:
        print("Error saving student records:", e)
        return False

# Calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "S"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 40:
        return "E"
    else:
        return "Fail"

# Calculate pass or fail
def status(percentage):
    if percentage >= 40:
        return "Pass"
    else:
        return "Fail"

# Read and validate five subject marks
def read_marks():
    marks = []

    for i in range(1, 6):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i}: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break

                print("Marks must be between 0 and 100.")

            except ValueError:
                print("Enter a valid number.")

    return marks

# Calculate result
def calculate_result(marks):
    total = sum(marks)
    percentage = total / 5

    return {
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "status": status(percentage)
    }

# Add student
def add_student():
    roll = input("Enter roll number: ").strip()

    # Added roll number validation
    if not roll:
        print("Roll number cannot be empty.")
        return

    if not all(c.isalnum() or c in "-_" for c in roll):
        print("Roll number can contain only letters, numbers, - and _.")
        return

    if roll in students:
        print("Roll number already exists.")
        return

    name = input("Enter student name: ").strip()

    if not name:
       print("Name cannot be empty.")
       return

    if not all(char.isalpha() or char.isspace() for char in name):
        print("Name must contain letters and spaces only.")
        return

    marks = read_marks()

    students[roll] = {
        "name": name,
        **calculate_result(marks)
    }

    if save_records():
        print("Student added successfully!")
    else:
        del students[roll]

# Display one student
def display_student(roll, student):
    print("\n--------------------------")
    print("Name:", student["name"])
    print("Roll Number:", roll)
    print("Marks:", student["marks"])
    print(f"Total: {student['total']:.2f}/500")
    print(f"Percentage: {student['percentage']:.2f}%")
    print("Grade:", student["grade"])
    print("Status:", student["status"])

# Display all students
def display_students():
    if not students:
        print("No student records found.")
        return

    for roll, student in students.items():
        display_student(roll, student)

# Search student
def search_student():
    roll = input("Enter roll number to search: ").strip()

    if roll in students:
        print("\nStudent found!")
        display_student(roll, students[roll])
    else:
        print("Student not found.")

# Update student marks
def update_student():
    roll = input("Enter roll number to update: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    print("Student:", students[roll]["name"])
    marks = read_marks()

    old_result = {
        key: students[roll][key]
        for key in ("marks", "total", "percentage", "grade", "status")
    }

    students[roll].update(calculate_result(marks))

    if save_records():
        print("Marks updated successfully!")
    else:
        students[roll].update(old_result)

# Delete student
def delete_student():
    roll = input("Enter roll number to delete: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    confirm = input("Delete this student? (y/n): ").strip().lower()

    if confirm == "y":
        deleted_student = students.pop(roll)

        if save_records():
            print("Student deleted successfully!")
        else:
            students[roll] = deleted_student

    else:
        print("Deletion cancelled.")

# Main program
students = load_records()

while True:
    print("\n===== STUDENT MARKS MANAGER =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you for using Student Marks Manager!")
        break
    else:
        print("Invalid choice. Try again.")
