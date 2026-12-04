import json

filename = "students.json"

with open(filename, "r", encoding="utf-8") as file:
    students = json.load(file)

student_id = input("Enter Student ID: ")

student_found = False

for student in students:
    if student["student_id"] == student_id:
        student_found = True

        print("\nStudent Found!")
        print("Student ID:", student["student_id"])
        print("Name:", student["name"])
        print("Current GPA:", student["gpa"])

        new_gpa = float(input("\nEnter New GPA: "))

        student["gpa"] = new_gpa

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

        print("\nStudent record updated successfully.")
        break

if not student_found:
    print("\nStudent not found.")