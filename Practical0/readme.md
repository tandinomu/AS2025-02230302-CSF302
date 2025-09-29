# CSF302 - Algorithm Design and Analysis
## Practical Report

## 1: Find Smallest and Largest Element

### Objective
Write a program to store random numbers into an array and find the smallest and largest number.

### Algorithm
1. Take input n 
2. Generate n random numbers and store in array
3. Initialize smallest and largest with first element
4. Loop through array and compare each element
5. Update smallest and largest accordingly
6. Display results

### Output Screenshot
![Practical 1 Output](./images/p1.png)

### Result
The program successfully finds the smallest and largest elements in the array.

---

## 2: Binary Search Algorithm

### Objective
Implement the Binary Search algorithm to search for an element in a sorted array.

### Algorithm
1. Take sorted array and target element
2. Set left = 0 and right = length - 1
3. While left <= right:
   - Calculate mid = (left + right) / 2
   - If arr[mid] equals target, return mid
   - If arr[mid] < target, search right half
   - If arr[mid] > target, search left half
4. Return -1 if not found

### Output Screenshot
![Practical 2 Output](./images/p2.png)

### Result
Binary search successfully locates elements in O(log n) time complexity.


## 3: Area and Volume Calculator

### Objective
Calculate area and volume of various geometric shapes.

### Shapes Implemented
1. Circle (Area) = πr²
2. Sphere (Volume) = 4/3 πr³
3. Cone (Volume) = 1/3 πr²h
4. Pyramid (Volume) = 1/3 × base_area × height
5. Cylinder (Volume) = πr²h
6. Rectangle (Area) = length × width
7. Regular Polygon (Area) = (n × s²) / (4 × tan(π/n))

### Output Screenshot
![Practical 3 Output](./images/p3.png)

### Result
The program correctly calculates areas and volumes for all geometric shapes.

---

## 4: Fibonacci Sequence

### Objective
Generate Fibonacci sequence up to n terms.

### Algorithm
1. Input number of terms n
2. Initialize first two terms: a=0, b=1
3. Print first two terms
4. For remaining terms:
   - Calculate c = a + b
   - Print c
   - Update a = b and b = c



### Output Screenshot
![Practical 4 Output](./images/p4.png)

### Result
Fibonacci sequence is generated correctly for any number of terms.

---

## 5: Frequency Count

### Objective
Count how many times each element appears in an array.

### Algorithm
1. Created empty dictionary for frequency
2. Loop through array
3. For each element, increment its count in dictionary
4. Display all elements with their frequencies


### Output Screenshot
![Practical 5 Output](./images/p5.png)

### Result
The program accurately counts the frequency of each element in the array.

---

## 6: Second Largest Element

### Objective
Find the second largest element in an array.

### Algorithm
1. Initialize first and second to -1
2. Loop through array
3. If element > first:
   - Update second = first
   - Update first = element
4. Else if element > second and element != first:
   - Update second = element
5. Display second largest


### Output Screenshot
![Practical 6 Output](./images/p6.png)

### Result
Successfully finds the second largest element handling duplicates correctly.

---

## 7: Linear Search Algorithm

### Objective
Implement linear search to find an element in an array.

### Algorithm
1. Take array and target element
2. Loop through array from index 0 to n-1
3. If arr[i] equals target, return i
4. If loop completes, return -1 (not found)


### Output Screenshot
![Practical 7 Output](./images/p7.png)

### Result
Linear search successfully finds elements with O(n) time complexity.

---

## 8: Duplicate Analysis

### Objective
Find total number of duplicate elements and the most repeating element in an array.

### Algorithm
1. Create frequency dictionary
2. Count occurrences of each element
3. Find elements with frequency > 1 (duplicates)
4. Find element with maximum frequency
5. Display results

### Output Screenshot
![Practical 8 Output](./images/p8.png)

### Result
Program correctly identifies all duplicates and finds the most frequently occurring element.

---

## Conclusion

All eight practicals were successfully implemented and tested. The programs demonstrate:
- Array manipulation techniques
- Searching algorithms (Linear and Binary)
- Mathematical computations
- Frequency analysis
- Duplicate detection

Each algorithm works correctly with proper time complexity and produces accurate results.

---

