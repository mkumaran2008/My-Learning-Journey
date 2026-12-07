from collections import defaultdict

students = [
    ("AI", "Arun"),
    ("CSE", "Bala"),
    ("AI", "Kumar"),
    ("CSE", "Ravi"),
    ("AI", "Priya")
]

# Create groups
departments = defaultdict(list)

# Add students to their departments
for department, name in students:
    departments[department].append(name)

# Display groups
for department, names in departments.items():
    print(department, ":", names)
