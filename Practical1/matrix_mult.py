import random

def multiply(A, B):
    n = len(A)
    C = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        C.append(row)
    
    ops = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
                ops += 1
    
    return C, ops

def print_mat(mat):
    for row in mat:
        print(row)

print("Matrix Multiplication")

n = int(input("Size (power of 2): "))

print("1. Random")
print("2. Manual")
ch = input("Pick: ")

if ch == '1':
    A = []
    B = []
    for i in range(n):
        rowA = []
        rowB = []
        for j in range(n):
            rowA.append(random.randint(1, 10))
            rowB.append(random.randint(1, 10))
        A.append(rowA)
        B.append(rowB)
else:
    print("Matrix A:")
    A = []
    for i in range(n):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        A.append(row)
    
    print("Matrix B:")
    B = []
    for i in range(n):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        B.append(row)

print("\nMatrix A:")
print_mat(A)
print("\nMatrix B:")
print_mat(B)

C, ops = multiply(A, B)

print("\nResult:")
print_mat(C)
print(f"\nMultiplications: {ops}")
print(f"Formula: n^3 = {n}^3 = {n**3}")

# classical multiplication is O(n^3)
# triple nested loop
# for 4x4 does 64 multiplications
# not good for big matrices