import json

students = [
    {"student_id": "S101", "name": "Alice", "gpa": 3.8},
    {"student_id": "S102", "name": "Bob", "gpa": 3.5},
    {"student_id": "S103", "name": "Charlie", "gpa": 3.9}
]

filename = "students.json"

with open(filename, "w", encoding="utf-8") as file:
    json.dump(students, file, indent=4)

with open(filename, "r", encoding="utf-8") as file:
    loaded_students = json.load(file)

print("Student Records")
print("--------------------------------")

for student in loaded_students:
    print(student["student_id"], student["name"], student["gpa"])

total_students = len(loaded_students)
print(f"\nTotal Students: {total_students}")

total_gpa = sum(student["gpa"] for student in loaded_students)
average_gpa = total_gpa / total_students

print(f"Average GPA: {average_gpa:.2f}")