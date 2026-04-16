'''
This program creates a random integer array,
sorts it, and reshapes it into a matrix.
'''

import numpy as np

arr = np.random.randint(1, 100, size=12)
print("Original :", arr)

arr.sort()
print("Sorted   :", arr)

matrix = arr.reshape(3, 4)
print("Reshaped (3x4):\n", matrix)