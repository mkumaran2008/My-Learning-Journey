import csv

# Read student data
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    print("Student Records:")

    for row in reader:
        print(row)

# Write new student data
with open("new_students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "marks"])
    writer.writerow(["Arun", 85])
    writer.writerow(["Kumar", 90])

print("New CSV file created!")
