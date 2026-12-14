import csv

students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append({
            "name": row["name"],
            "department": row["department"],
            "marks": int(row["marks"])
        })

print("STUDENT REPORT")

for student in students:
    print(
        student["name"],
        "-",
        student["department"],
        "-",
        student["marks"]
    )

# Find the highest scorer
topper = max(students, key=lambda student: student["marks"])

print("\nTopper:", topper["name"])
print("Highest marks:", topper["marks"])
