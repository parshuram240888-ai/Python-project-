"""
STUDENT RESULT MANAGEMENT SYSTEM
A simple menu-driven Python project using file handling (JSON storage).
"""

import json
import os

DATA_FILE = "students.json"


# ---------- File Handling ----------

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


# ---------- Grade Calculation ----------

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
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


# ---------- Core Features ----------

def add_student():
    data = load_data()

    roll = input("Enter Roll Number: ").strip()
    if roll in data:
        print("Student with this roll number already exists!\n")
        return

    name = input("Enter Student Name: ").strip()

    try:
        num_subjects = int(input("Enter number of subjects: "))
    except ValueError:
        print("Invalid number entered.\n")
        return

    subjects = {}
    total = 0

    for i in range(num_subjects):
        sub_name = input(f"Enter name of subject {i + 1}: ").strip()
        try:
            marks = float(input(f"Enter marks for {sub_name} (out of 100): "))
        except ValueError:
            print("Invalid marks entered, setting to 0.")
            marks = 0
        subjects[sub_name] = marks
        total += marks

    percentage = total / num_subjects
    grade = calculate_grade(percentage)

    data[roll] = {
        "name": name,
        "subjects": subjects,
        "total": total,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    save_data(data)
    print(f"\nRecord for {name} added successfully!\n")


def view_result():
    data = load_data()
    roll = input("Enter Roll Number to view result: ").strip()

    if roll not in data:
        print("No record found for this roll number.\n")
        return

    student = data[roll]
    print("\n--------- RESULT CARD ---------")
    print(f"Roll Number : {roll}")
    print(f"Name        : {student['name']}")
    print("Subjects    :")
    for sub, marks in student["subjects"].items():
        print(f"   {sub:<20}: {marks}")
    print(f"Total       : {student['total']}")
    print(f"Percentage  : {student['percentage']}%")
    print(f"Grade       : {student['grade']}")
    print("--------------------------------\n")


def view_all_students():
    data = load_data()
    if not data:
        print("No records found.\n")
        return

    print("\n{:<12}{:<20}{:<12}{:<10}".format("Roll No", "Name", "Percentage", "Grade"))
    print("-" * 54)
    for roll, student in data.items():
        print("{:<12}{:<20}{:<12}{:<10}".format(
            roll, student["name"], student["percentage"], student["grade"]
        ))
    print()


def update_student():
    data = load_data()
    roll = input("Enter Roll Number to update: ").strip()

    if roll not in data:
        print("No record found for this roll number.\n")
        return

    print("What do you want to update?")
    print("1. Name")
    print("2. Marks (re-enter all subjects)")
    choice = input("Enter choice: ").strip()

    if choice == "1":
        new_name = input("Enter new name: ").strip()
        data[roll]["name"] = new_name
        save_data(data)
        print("Name updated successfully!\n")

    elif choice == "2":
        try:
            num_subjects = int(input("Enter number of subjects: "))
        except ValueError:
            print("Invalid number entered.\n")
            return

        subjects = {}
        total = 0
        for i in range(num_subjects):
            sub_name = input(f"Enter name of subject {i + 1}: ").strip()
            try:
                marks = float(input(f"Enter marks for {sub_name} (out of 100): "))
            except ValueError:
                marks = 0
            subjects[sub_name] = marks
            total += marks

        percentage = total / num_subjects
        grade = calculate_grade(percentage)

        data[roll]["subjects"] = subjects
        data[roll]["total"] = total
        data[roll]["percentage"] = round(percentage, 2)
        data[roll]["grade"] = grade

        save_data(data)
        print("Marks updated successfully!\n")
    else:
        print("Invalid choice.\n")


def delete_student():
    data = load_data()
    roll = input("Enter Roll Number to delete: ").strip()

    if roll not in data:
        print("No record found for this roll number.\n")
        return

    confirm = input(f"Are you sure you want to delete record of {data[roll]['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        del data[roll]
        save_data(data)
        print("Record deleted successfully!\n")
    else:
        print("Deletion cancelled.\n")


# ---------- Menu ----------

def main_menu():
    while True:
        print("========= STUDENT RESULT MANAGEMENT SYSTEM =========")
        print("1. Add Student Result")
        print("2. View Result (by Roll Number)")
        print("3. View All Students")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. Exit")
        print("======================================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_result()
        elif choice == "3":
            view_all_students()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main_menu()
