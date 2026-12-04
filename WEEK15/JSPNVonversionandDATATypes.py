import json

student = {
    "student_id": "S101",
    "name": "Alice",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.8,
    "active": True,
    "courses": ["Python", "Database"]
}

json_string = json.dumps(student, indent=4)

print("JSON String:")
print(json_string)

converted_student = json.loads(json_string)

print("\nStudent Information")
print("Student ID:", converted_student["student_id"])
print("Name:", converted_student["name"])
print("GPA:", converted_student["gpa"])
print("Courses:", converted_student["courses"])

print("\nData Types")
print("Original Type:", type(student))
print("JSON Type:", type(json_string))
print("Converted Type:", type(converted_student))