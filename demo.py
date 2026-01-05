import random

# =========================
# Simple Student Management System
# =========================

students = []

def add_student(name, age, grade):
    """Add a new student to the list."""
    student = {
        "name": name,
        "age": age,
        "grade": grade,
        "id": random.randint(1000, 9999)
    }
    students.append(student)
    print(f"Added student {name} with ID {student['id']}.")

def remove_student(student_id):
    """Remove a student by their ID."""
    global students
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print(f"Removed student {student['name']} (ID {student_id}).")
            return
    print(f"No student found with ID {student_id}.")

def list_students():
    """List all students."""
    if not students:
        print("No students available.")
        return
    print("Students List:")
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Grade: {s['grade']}")

def average_grade():
    """Calculate the average grade."""
    if not students:
        print("No students to calculate average grade.")
        return
    total = sum(s["grade"] for s in students)
    avg = total / len(students)
    print(f"Average grade: {avg:.2f}")

def main():
    while True:
        print("\n--- Student Management ---")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. List Students")
        print("4. Average Grade")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            grade = float(input("Grade: "))
            add_student(name, age, grade)
        elif choice == "2":
            sid = int(input("Enter Student ID to remove: "))
            remove_student(sid)
        elif choice == "3":
            list_students()
        elif choice == "4":
            average_grade()
        elif choice == "5":
            print("Goodbye!")
