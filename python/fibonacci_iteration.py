# Fibonacci sequence using iteration

a = 0
b = 1

for i in range(7):

    print(a, end=" ")

    next_number = a + b

    a = b
    b = next_number
