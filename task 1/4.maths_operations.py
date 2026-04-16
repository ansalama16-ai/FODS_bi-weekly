import math
num = float(input("Enter a number:"))
print("Cube =", num ** 3)
print("Cube root =", num **(1/3))

if num > 0:
    print("Natural log =", math.log(num))
    print("Log base 2 =", math.log2(num))
else:
    print("Natural log = Not defined")
    print("Log base 2 = Not defined")

print("Number^6 =", num ** 6)