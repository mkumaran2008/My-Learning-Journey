student = {
    "name": "Kumar",
    "marks": 92,
    "department": "AI&DS"
}

# GET
print("Marks:", student.get("marks"))

# KEYS
print("Keys:", student.keys())

# VALUES
print("Values:", student.values())

# ITEMS
for key, value in student.items():
    print(key, ":", value)

# UPDATE
student.update({"marks": 95, "year": 1})
print("Updated:", student)

# POP
student.pop("department")
print("Final:", student)
