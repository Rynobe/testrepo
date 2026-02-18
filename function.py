def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    # BUG: variable name typo (count vs counts)
    return total / counts


data = [10, 20, 30, 40]
counts = len(data)

avg = calculate_average(data)
print("Average:", avg)
