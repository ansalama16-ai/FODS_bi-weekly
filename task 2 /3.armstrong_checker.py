def is_armstrong(s):
    if not s.isdigit():
        return "Invalid input"
    
    num = int(s)
    power = len(s)
    total = 0

    for digit in s:
        total += int(digit) ** power

    if total == num:
        return "Armstrong number"
    else:
        return "Not an Armstrong number"

value = input("Enter a number: ")
result = is_armstrong(value)
print("Result:", result)