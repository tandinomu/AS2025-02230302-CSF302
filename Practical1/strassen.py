import random

def classical(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    ops = 0
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
                ops += 1
    return C, ops

def add(A, B):
    n = len(A)
    C = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(A[i][j] + B[i][j])
        C.append(row)
    return C

def sub(A, B):
    n = len(A)
    C = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(A[i][j] - B[i][j])
        C.append(row)
    return C

def strassen(A, B):
    n = len(A)
    
    if n == 1:
        return [[A[0][0] * B[0][0]]], 1
    
    m = n // 2
    
    A11 = [row[:m] for row in A[:m]]
    A12 = [row[m:] for row in A[:m]]
    A21 = [row[:m] for row in A[m:]]
    A22 = [row[m:] for row in A[m:]]
    
    B11 = [row[:m] for row in B[:m]]
    B12 = [row[m:] for row in B[:m]]
    B21 = [row[:m] for row in B[m:]]
    B22 = [row[m:] for row in B[m:]]
    
    cnt = 0
    
    M1, c1 = strassen(add(A11, A22), add(B11, B22))
    cnt += c1
    M2, c2 = strassen(add(A21, A22), B11)
    cnt += c2
    M3, c3 = strassen(A11, sub(B12, B22))
    cnt += c3
    M4, c4 = strassen(A22, sub(B21, B11))
    cnt += c4
    M5, c5 = strassen(add(A11, A12), B22)
    cnt += c5
    M6, c6 = strassen(sub(A21, A11), add(B11, B12))
    cnt += c6
    M7, c7 = strassen(sub(A12, A22), add(B21, B22))
    cnt += c7
    
    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)
    
    C = []
    for i in range(m):
        C.append(C11[i] + C12[i])
    for i in range(m):
        C.append(C21[i] + C22[i])
    
    return C, cnt

def print_mat(mat):
    for row in mat:
        print(row)

print("Strassen vs Classical")

n = int(input("Size (power of 2): "))

A = [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]
B = [[random.randint(1, 10) for _ in range(n)] for _ in range(n)]

print("\nMatrix A:")
print_mat(A)
print("\nMatrix B:")
print_mat(B)

print("\n--- Classical ---")
C1, ops1 = classical(A, B)
print("Result:")
print_mat(C1)
print("Operations:", ops1)

print("\n--- Strassen ---")
C2, ops2 = strassen(A, B)
print("Result:")
print_mat(C2)
print("Operations:", ops2)

print("\nComparison:")
print(f"Classical: {ops1}")
print(f"Strassen: {ops2}")

# strassen is O(n^2.807) better than O(n^3)
# uses 7 multiplications instead of 8
# good for big matrices
# small ones classical is fine