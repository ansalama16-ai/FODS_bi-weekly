start = int(input("Enter starting number:"))
end = int(input("Enter ending number:"))
count = 0
print("Numbers divisible by 9 but not by 6 are:")
for num in range(start, end + 1):
    if num % 9 == 0 and num % 6 != 0:
        print(num, end=" ")
        count += 1

print("\nTotal numbers found =", count)