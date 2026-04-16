pos_sum = 0
neg_sum = 0

while True:
    print("1. Enter number")
    print("2. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        num = float(input("Enter a number: "))
        if num > 0:
            pos_sum += num
        elif num < 0:
            neg_sum += num
    elif choice == "2":
        break
    else:
        print("Invalid choice")

print("Sum of positive numbers:", pos_sum)
print("Sum of negative numbers:", neg_sum)