students = [
    {"name": "Arun", "marks": 85},
    {"name": "Kumar", "marks": None},
    {"name": "Priya", "marks": 95},
    {"name": "Bala", "marks": None},
    {"name": "Sam", "marks": 75}
]

# Identify missing values
print("MISSING VALUE REPORT")

for student in students:
    if student["marks"] is None:
        print(student["name"], "- Marks missing")

# Remove records with missing marks
cleaned_students = []

for student in students:
    if student["marks"] is not None:
        cleaned_students.append(student)

print("\nCLEANED DATA")

for student in cleaned_students:
    print(student)

# Calculate average
marks = [student["marks"] for student in cleaned_students]

average = sum(marks) / len(marks)

print("\nAverage marks:", average)
