def count_numbers(lst):
    result = {}
    for num in lst:
        if num in result:
            result[num] += 1
        else:
            result[num] = 1
    return result

list1 = [1, 2, 2, 3, 1, 4]
list2 = [5, 5, 5, 6, 7]
list3 = [9, 8, 7, 8, 9, 9]

print("List 1:", count_numbers(list1))
print("List 2:", count_numbers(list2))
print("List 3:", count_numbers(list3))