from collections import Counter, defaultdict

registrations = [
    ("AI", "Arun"),
    ("CSE", "Bala"),
    ("AI", "Kumar"),
    ("CSE", "Ravi"),
    ("AI", "Priya"),
    ("ECE", "Sam")
]

# Count registrations
counts = Counter(
    department for department, name in registrations
)

# Group students
groups = defaultdict(list)

for department, name in registrations:
    groups[department].append(name)

# Display results
for department, count in counts.items():
    print(department, ":", count, "students")
    print("Names:", groups[department])
