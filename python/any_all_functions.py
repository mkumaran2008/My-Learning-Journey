marks = [85, 92, 35, 78]

# ANY
at_least_one_passed = any(mark >= 40 for mark in marks)
print("At least one passed:", at_least_one_passed)

# ALL
everyone_passed = all(mark >= 40 for mark in marks)
print("Everyone passed:", everyone_passed)

# ALL POSITIVE
numbers = [10, 20, 30, 40]

all_positive = all(number > 0 for number in numbers)
print("All numbers are positive:", all_positive)

# ANY EVEN
any_even = any(number % 2 == 0 for number in numbers)
print("At least one even number:", any_even)
