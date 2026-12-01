# Addition using lambda

add = lambda a, b: a + b

print("Addition:", add(10, 5))


# Square using lambda

square = lambda x: x * x

print("Square:", square(6))


# Check even or odd

check_number = lambda x: "Even" if x % 2 == 0 else "Odd"

print("Number:", check_number(7))


# Find the larger number

maximum = lambda a, b: a if a > b else b

print("Maximum:", maximum(25, 40))
