import csv
import json

# --------------------------------
# 1. TEXT FILE: names.txt
# --------------------------------

names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

# Write names into a text file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("Names from names.txt:")

# Read names with line numbers
with open("names.txt", "r") as file:
    for line_number, name in enumerate(file, start=1):
        print(f"{line_number}. {name.strip()}")


# --------------------------------
# 2. CSV FILE: students.csv
# --------------------------------

students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 48},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 60}
]

# Write student details into CSV
with open("students.csv", "w", newline="") as file:
    fieldnames = ["name", "marks"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(students)

# Read CSV using DictReader
print("\nStudents with marks above 60:")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for student in reader:
        if int(student["marks"]) > 60:
            print(f"Above 60: {student['name']} {student['marks']}")


# --------------------------------
# 3. JSON FILE: students.json
# --------------------------------

# Save student details into JSON
with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

# Read JSON file
print("\nStudents from students.json:")

with open("students.json", "r") as file:
    data = json.load(file)

    for student in data:
        print(f"{student['name']} - {student['marks']}")


# --------------------------------
# 4. HANDLE MISSING FILE
# --------------------------------

try:
    with open("missing.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("\nmissing.txt -> File not found")

