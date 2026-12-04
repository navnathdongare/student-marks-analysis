import json
import os

FILE = "students.json"

def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_students(students):
    with open(FILE, "w") as f:
        json.dump(students, f, indent=4)

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"

def add_student(students):
    print("\n===== ADD NEW STUDENT =====")

    roll = input("Enter Roll Number: ")

    if any(s["roll"] == roll for s in students):
        print("Roll number already exists!")
        return

    name = input("Enter Student Name: ").strip()
    student_class = input("Enter Class: ").strip()

    subjects = ["Maths", "Python", "C++", "Statistics", "English"]
    marks = {}

    for subject in subjects:
        while True:
            try:
                mark = int(input(subject + " Marks (0-100): "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                print("Enter marks between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks.values())
    average = total / len(subjects)
    percentage = (total / 500) * 100
    grade = calculate_grade(percentage)

    student = {
        "roll": roll,
        "name": name,
        "class": student_class,
        "marks": marks,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    save_students(students)

    print("\nStudent added successfully!")

def search_student(students):
    name = input("\nEnter Student Name: ").strip().lower()

    found = [
        s for s in students
        if name in s["name"].lower()
    ]

    if not found:
        print("Student not found!")
        return

    for s in found:
        print("\n===== STUDENT DETAILS =====")
        print("Roll Number:", s["roll"])
        print("Name:", s["name"])
        print("Class:", s["class"])

        print("\n----- SUBJECT MARKS -----")
        for subject, mark in s["marks"].items():
            print(subject, ":", mark)

        print("\nTotal:", s["total"], "/ 500")
        print("Average:", s["average"])
        print("Percentage:", s["percentage"], "%")
        print("Grade:", s["grade"])

def view_all_students(students):
    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No students available.")
        return

    for s in students:
        print(
            "Roll:", s["roll"],
            "| Name:", s["name"],
            "| Percentage:", s["percentage"], "%"
        )

def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add New Student")
        print("2. Search Student by Name")
        print("3. View All Students")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            search_student(students)

        elif choice == "3":
            view_all_students(students)

        elif choice == "4":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
