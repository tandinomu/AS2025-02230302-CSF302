import random
import time

steps = 0

def merge_sort(arr):
    global steps
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    global steps
    result = []
    i = 0
    j = 0
    
    while i < len(left) and j < len(right):
        steps += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
        
    return result

def sort_desc(arr):
    n = len(arr)
    for i in range(n):
        max_i = i
        for j in range(i+1, n):
            if arr[j] > arr[max_i]:
                max_i = j
        arr[i], arr[max_i] = arr[max_i], arr[i]
    return arr

arr = []

while True:
    print("\nMerge Sort Menu")
    print("1. Generate random")
    print("2. Display array")
    print("3. Sort ascending")
    print("4. Sort descending")
    print("5. Test random data")
    print("6. Test sorted data")
    print("7. Test reverse data")
    print("0. Exit")
    
    ch = input("Choice: ")
    
    if ch == '1':
        n = int(input("Size: "))
        arr = []
        for i in range(n):
            arr.append(random.randint(1, 1000))
        print(f"Generated {n} numbers")
    
    elif ch == '2':
        if len(arr) == 0:
            print("Empty array")
        else:
            print("Array:", arr)
    
    elif ch == '3':
        if len(arr) == 0:
            print("Generate numbers first")
        else:
            steps = 0
            arr = merge_sort(arr.copy())
            print("Sorted:", arr)
            print("Steps:", steps)
    
    elif ch == '4':
        if len(arr) == 0:
            print("Generate numbers first")
        else:
            arr = sort_desc(arr.copy())
            print("Sorted desc:", arr)
    
    elif ch == '5':
        n = int(input("Size: "))
        test = [random.randint(1, 1000) for _ in range(n)]
        steps = 0
        t1 = time.time()
        merge_sort(test.copy())
        t2 = time.time()
        print("Steps:", steps)
        print("Time:", t2 - t1)
    
    elif ch == '6':
        n = int(input("Size: "))
        test = list(range(1, n+1))
        steps = 0
        t1 = time.time()
        merge_sort(test.copy())
        t2 = time.time()
        print("Steps:", steps)
        print("Time:", t2 - t1)
    
    elif ch == '7':
        n = int(input("Size: "))
        test = list(range(n, 0, -1))
        steps = 0
        t1 = time.time()
        merge_sort(test.copy())
        t2 = time.time()
        print("Steps:", steps)
        print("Time:", t2 - t1)
    
    elif ch == '0':
        break

# merge sort is O(n log n) always
# doesn't matter if array is random, sorted, or reversed
# always splits and merges same way