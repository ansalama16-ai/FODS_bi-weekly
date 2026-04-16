numbers = list(map(int, input("Enter numbers separated by space: ").split()))

unique_numbers = sorted(set(numbers))

print("Result:", unique_numbers)