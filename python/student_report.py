students = ["Arun", "Kumar", "Priya", "Lakshmi"]
marks = [85, 92, 88, 95]

print("STUDENT REPORT")

for number, (name, mark) in enumerate(
    zip(students, marks), start=1
):
    print(f"{number}. {name} - {mark} marks")

print("\nHighest mark:", max(marks))
print("Average mark:", sum(marks) / len(marks))
