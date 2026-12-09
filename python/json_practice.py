import json

# Student information
student = {
    "name": "Kumar",
    "age": 18,
    "department": "AI & Data Science",
    "skills": ["Python", "C", "SQL"]
}

# Convert dictionary into JSON string
json_data = json.dumps(student, indent=4)

print("JSON DATA:")
print(json_data)

# Convert JSON string back into dictionary
python_data = json.loads(json_data)

print("\nStudent Name:", python_data["name"])
print("Department:", python_data["department"])
print("Skills:", python_data["skills"])
