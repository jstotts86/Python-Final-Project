import json
import os

script_dir = os.path.dirname(os.path.abspath(__file__))

filename = input("Enter JSON filename: ")
filepath = os.path.join(script_dir, filename)

try:
    with open(filepath, "r", encoding="utf-8") as file:
        students = json.load(file)

except FileNotFoundError:
    print("Error: File not found.")

except json.JSONDecodeError:
    print("Error: Invalid JSON format.")

except PermissionError:
    print("Error: Permission denied.")

else:
    valid_data = True

    if not isinstance(students, list):
        valid_data = False
    else:
        for student in students:
            if (
                not isinstance(student, dict)
                or "student_id" not in student
                or "name" not in student
                or "gpa" not in student
            ):
                valid_data = False
                break

    if valid_data:
        print("JSON loaded successfully.")
        print(f"Total Students: {len(students)}")
    else:
        print("Error: Unexpected student data structure.")

finally:
    print("File operation completed.")