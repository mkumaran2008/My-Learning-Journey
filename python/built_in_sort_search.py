numbers = [45, 12, 78, 23, 56, 10]

# Sort in ascending order
ascending = sorted(numbers)

print("Ascending:", ascending)

# Sort in descending order
descending = sorted(numbers, reverse=True)

print("Descending:", descending)

# Search for a number
target = 23

if target in numbers:
    print("Number found")

    print("Index:", numbers.index(target))

else:
    print("Number not found")
