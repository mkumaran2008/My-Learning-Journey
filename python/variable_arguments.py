# USING *args

def calculate_total(*args):
    total = 0

    for number in args:
        total += number

    return total

print("Total:", calculate_total(10, 20, 30))
print("Total:", calculate_total(5, 10, 15, 20))


# USING **kwargs

def display_student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

display_student(
    name="Kumar",
    department="AI&DS",
    year=1
)
