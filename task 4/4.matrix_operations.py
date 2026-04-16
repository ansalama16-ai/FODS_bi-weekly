'''
This program inputs two matrices and performs
addition, subtraction, and multiplication using NumPy.
'''

import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter rows for {name}: "))
    cols = int(input(f"Enter cols for {name}: "))
    print(f"Enter {rows*cols} elements for {name}:")
    data = list(map(int, input().split()))
    return np.array(data).reshape(rows, cols)

try:
    A = input_matrix("Matrix A")
    B = input_matrix("Matrix B")

    if A.shape != B.shape:
        raise ValueError("Matrices must have same dimensions for addition/subtraction.")

    print("A + B =\n", A + B)
    print("A - B =\n", A - B)

    if A.shape[1] != B.shape[0]:
        raise ValueError("Columns of A must equal rows of B for multiplication.")

    print("A * B =\n", np.dot(A, B))

except ValueError as e:
    print(f"Error: {e}")