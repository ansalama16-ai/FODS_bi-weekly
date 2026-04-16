def addition(a, b):
    return a + b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

def floor_division(a, b):
    return a // b

def exponentiation(a, b):
    return a ** b

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Addition:", addition(x, y))
print("Multiplication:", multiplication(x, y))
print("Division:", division(x, y))
print("Floor Division:", floor_division(x, y))
print("Exponentiation:", exponentiation(x, y))