num = input("Enter a positive integer: ")
if num.isdigit():
    num = int(num)
    if num >= 0:
        factorial = 1
        for i in range(1, num + 1):
            factorial *= i
        print("Factorial of", num, "is:", factorial)
    else:
        print("Invalid input! Please enter a positive integer.")
else:
    print("Invalid input! Please enter a positive integer.")