# ZIP EXAMPLE
names = ["Arun", "Kumar", "Deepak"]
marks = [85, 92, 78]

combined = list(zip(names, marks))

print("Student Records:")
print(combined)


# ENUMERATE EXAMPLE
students = ["Arun", "Kumar", "Deepak"]

print("Student List:")

for index, name in enumerate(students, start=1):
    print(index, name)
