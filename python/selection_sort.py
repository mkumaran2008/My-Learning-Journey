numbers = [5, 3, 8, 1, 2]

n = len(numbers)

for i in range(n):

    min_index = i

    for j in range(i + 1, n):

        if numbers[j] < numbers[min_index]:
            min_index = j

    # Swap the smallest element
    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

print("Sorted array:", numbers)
