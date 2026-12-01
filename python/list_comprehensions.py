# Create squares using list comprehension

squares = [number ** 2 for number in range(1, 6)]

print("Squares:", squares)


# Get even numbers from 1 to 10

even_numbers = [
    number
    for number in range(1, 11)
    if number % 2 == 0
]

print("Even Numbers:", even_numbers)


# Convert names into uppercase

names = ["arun", "kumar", "deepak"]

uppercase_names = [name.upper() for name in names]

print("Uppercase Names:", uppercase_names)
