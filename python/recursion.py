# Countdown using recursion

def countdown(n):

    if n == 0:
        print("Finished")
        return

    print(n)

    countdown(n - 1)


# Factorial using recursion

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


countdown(5)

print("Factorial:", factorial(5))
