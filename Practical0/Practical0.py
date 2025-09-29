import random
import math

# Problem 1
def find_min_max():
    print("\n--- Find Smallest and Largest ---")
    n = int(input("How many numbers? "))
    arr = []
    for i in range(n):
        arr.append(random.randint(1, 100))
    print("Array:", arr)
    
    smallest = arr[0]
    largest = arr[0]
    for num in arr:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num
    
    print("Smallest:", smallest)
    print("Largest:", largest)


# Problem 2
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def run_binary_search():
    print("\n--- Binary Search ---")
    arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 67, 78]
    print("Array:", arr)
    target = int(input("Search for: "))
    idx = binary_search(arr, target)
    if idx != -1:
        print("Found at position", idx)
    else:
        print("Not found")


# Problem 3
def shapes():
    print("\n--- Area/Volume Calculator ---")
    print("1. Circle")
    print("2. Sphere") 
    print("3. Cone")
    print("4. Pyramid")
    print("5. Cylinder")
    print("6. Rectangle")
    print("7. Polygon")
    
    ch = int(input("Pick one: "))
    
    if ch == 1:
        r = float(input("Radius: "))
        print("Area =", math.pi * r * r)
    elif ch == 2:
        r = float(input("Radius: "))
        print("Volume =", (4/3) * math.pi * r * r * r)
    elif ch == 3:
        r = float(input("Base radius: "))
        h = float(input("Height: "))
        print("Volume =", (1/3) * math.pi * r * r * h)
    elif ch == 4:
        b = float(input("Base area: "))
        h = float(input("Height: "))
        print("Volume =", (1/3) * b * h)
    elif ch == 5:
        r = float(input("Radius: "))
        h = float(input("Height: "))
        print("Volume =", math.pi * r * r * h)
    elif ch == 6:
        l = float(input("Length: "))
        w = float(input("Width: "))
        print("Area =", l * w)
    elif ch == 7:
        n = int(input("Number of sides: "))
        s = float(input("Side length: "))
        print("Area =", (n * s * s) / (4 * math.tan(math.pi / n)))


# Problem 4
def fib():
    print("\n--- Fibonacci ---")
    n = int(input("How many terms? "))
    
    a = 0
    b = 1
    print(a, end=" ")
    if n > 1:
        print(b, end=" ")
    
    for i in range(2, n):
        c = a + b
        print(c, end=" ")
        a = b
        b = c
    print()


# Problem 5  
def freq_count():
    print("\n--- Frequency Count ---")
    n = int(input("Array size: "))
    arr = []
    for i in range(n):
        arr.append(random.randint(1, 20))
    print("Array:", arr)
    
    freq = {}
    for x in arr:
        if x in freq:
            freq[x] += 1
        else:
            freq[x] = 1
    
    print("\nFrequency:")
    for k in sorted(freq.keys()):
        print(k, "appears", freq[k], "times")


# Problem 6
def second_max():
    print("\n--- Second Largest ---")
    n = int(input("Array size: "))
    arr = []
    for i in range(n):
        arr.append(random.randint(1, 100))
    print("Array:", arr)
    
    first = -1
    second = -1
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    if second == -1:
        print("No second largest found")
    else:
        print("Second largest:", second)


# Problem 7
def linear_search(arr, x):
    for i in range(len(arr)):
        if arr[i] == x:
            return i
    return -1

def run_linear_search():
    print("\n--- Linear Search ---")
    n = int(input("Array size: "))
    arr = []
    for i in range(n):
        arr.append(random.randint(1, 50))
    print("Array:", arr)
    
    x = int(input("Search for: "))
    pos = linear_search(arr, x)
    if pos != -1:
        print("Found at index", pos)
    else:
        print("Not found")


# Problem 8
def duplicates():
    print("\n--- Duplicate Analysis ---")
    n = int(input("Array size: "))
    arr = []
    for i in range(n):
        arr.append(random.randint(1, 15))
    print("Array:", arr)
    
    count = {}
    for x in arr:
        if x in count:
            count[x] += 1
        else:
            count[x] = 1
    
    dup = []
    for k, v in count.items():
        if v > 1:
            dup.append(k)
    
    print("Duplicates:", dup)
    print("Total duplicates:", len(dup))
    
    max_freq = 0
    most_common = []
    for k, v in count.items():
        if v > max_freq:
            max_freq = v
            most_common = [k]
        elif v == max_freq:
            most_common.append(k)
    
    print("Most repeating:", most_common, "appears", max_freq, "times")


# Main
while True:
    print("\n" + "="*40)
    print("CSF302 Practicals")
    print("="*40)
    print("1. Min/Max")
    print("2. Binary Search")
    print("3. Area/Volume")
    print("4. Fibonacci")
    print("5. Frequency")
    print("6. Second Largest")
    print("7. Linear Search")
    print("8. Duplicates")
    print("0. Exit")
    
    choice = input("\nChoice: ")
    
    if choice == '1':
        find_min_max()
    elif choice == '2':
        run_binary_search()
    elif choice == '3':
        shapes()
    elif choice == '4':
        fib()
    elif choice == '5':
        freq_count()
    elif choice == '6':
        second_max()
    elif choice == '7':
        run_linear_search()
    elif choice == '8':
        duplicates()
    elif choice == '0':
        break
    else:
        print("Invalid choice")