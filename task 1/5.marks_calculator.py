m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))
m5 = float(input("Enter marks of subject 5: "))
m6 = float(input("Enter marks of subject 6: "))

total = m1 + m2 + m3 + m4 + m5 + m6
average = total / 6
percentage = (total/600) * 100

if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

print("Total =", total)
print("Average =",average)
print("Percentage =", percentage)
print("Grade =", grade)