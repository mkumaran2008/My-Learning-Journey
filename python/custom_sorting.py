#example 1
names = ["Kumar", "arun", "Deepak", "bala"]

sorted_names = sorted(names, key=str.lower)

print(sorted_names)

#example 2
students = [
    ("Arun", 85),
    ("Kumar", 92),
    ("Deepak", 78)
]

ranked = sorted(
    students,
    key=lambda student: student[1],
    reverse=True
)

print(ranked)
