from functools import reduce

numbers = [10, 20, 30, 40, 50]

# MAP - Double every number

doubled = list(map(lambda x: x * 2, numbers))

print("Doubled Numbers:", doubled)


# FILTER - Select numbers greater than 25

filtered = list(filter(lambda x: x > 25, numbers))

print("Filtered Numbers:", filtered)


# REDUCE - Calculate the total

total = reduce(lambda a, b: a + b, numbers)

print("Total:", total)
