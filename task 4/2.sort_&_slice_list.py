'''
This program takes 12+ numbers as input,
sorts them, and performs slicing.
'''

nums = list(map(int, input("Enter at least 12 numbers separated by spaces: ").split()))
nums.sort()

print("Sorted list :", nums)
print("Index 3-6   :", nums[3:6])
print("Index 6-9   :", nums[6:9])
print("Index 4-10  :", nums[4:10])