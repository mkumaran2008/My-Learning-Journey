import json

student = {
    "name": "Kumar",
    "age": 18,
    "department": "AI & Data Science",
    "skills": ["Python", "C", "SQL"]
}

# Save data into JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Student data saved successfully!")

# Read data from JSON file
with open("student.json", "r") as file:
    saved_data = json.load(file)

print("Student Name:", saved_data["name"])
print("Department:", saved_data["department"])
print("Skills:", saved_data["skills"])
