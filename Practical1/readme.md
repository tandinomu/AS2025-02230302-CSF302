# CSF302 - Algorithm Design and Analysis
## Practical 1 Report

## Q1: Prime Number Testing

### Objective
Test whether a number is prime using two algorithms and compare their performance.

### Algorithms Implemented

**1. Naive Method**
- Check divisibility from 2 to n-1
- Time Complexity: O(n)

**2. Optimized Method**
- Check divisibility up to √n
- Time Complexity: O(√n)

**3. Sieve of Eratosthenes (Optional)**
- Find all primes up to n
- Time Complexity: O(n log log n)

### Test Results

#### Step Count Comparison Table

| Number | Naive Result | Optimized Result | Naive Steps | Optimized Steps | Efficiency Gain |
|--------|--------------|------------------|-------------|-----------------|-----------------|
| 17     | Prime        | Prime            | 15          | 1               | 14              |
| 100    | Not Prime    | Not Prime        | 1           | 0               | 1               |
| 29     | Prime        | Prime            | 27          | 2               | 25              |
| 48     | Not Prime    | Not Prime        | 1           | 0               | 1               |
| 97     | Prime        | Prime            | 95          | 4               | 91              |
| 121    | Not Prime    | Not Prime        | 10          | 5               | 5               |
| 2      | Prime        | Prime            | 0           | 0               | 0               |
| 51     | Not Prime    | Not Prime        | 2           | 1               | 1               |
| 73     | Prime        | Prime            | 71          | 3               | 68              |
| 200    | Not Prime    | Not Prime        | 1           | 0               | 1               |

**Total Steps - Naive: 223**  
**Total Steps - Optimized: 16**  
**Total Efficiency Gain: 207 steps saved**

### Output Screenshot
![Q1 Output](./images/q1.png)

### Complexity Graph
![Prime Testing Comparison Graph](./images/q1_graph.png)

*Graph showing step counts for Naive vs Optimized methods*

### Analysis
The optimized method performs significantly better than the naive method, especially for larger numbers. For a number n=100, the naive method performs approximately 98 checks while the optimized method only needs around 10 checks.

---

## Q2: Merge Sort Analysis

### Objective
Implement merge sort and analyze step counts for different input types through a menu-driven program.

### Algorithm
Merge Sort uses divide and conquer:
1. Divide array into two halves
2. Recursively sort each half
3. Merge the sorted halves

Time Complexity: O(n log n) for all cases


![Random Data Test](./images/q2.1.png)


![Reverse Data Test](./images/q2.2.png)

#### Sample Array Operations
**Original Array:** [421, 586, 723, 780, 751, 787, 699, 243, 488, 101]  
**Sorted Descending:** [787, 780, 751, 723, 699, 586, 488, 421, 243, 101]

### Step Count Comparison Table

| Data Type | Array Size | Step Count | Time (seconds) |
|-----------|------------|------------|----------------|
| Random    | 100        | 550        | 0.000436       |
| Sorted    | 100        | ~545       | ~0.000400      |
| Reverse   | 100        | 356        | 0.000642       |

### Complexity Graph
![Merge Sort Comparison](./images/q2_graph.png)

*Graph showing merge sort performance on different input types*

### Analysis
Merge sort shows consistent O(n log n) performance regardless of input order. The step counts for random, sorted, and reverse-sorted arrays are similar, demonstrating that merge sort does not have a worst case degradation like some other sorting algorithms.

---

## Q3: Square Matrix Multiplication

### Objective
Multiply two square matrices and count basic operations.

### Algorithm
Classical matrix multiplication using three nested loops:
```
for i = 1 to n
    for j = 1 to n
        for k = 1 to n
            C[i][j] += A[i][k] * B[k][j]
```

Time Complexity: O(n³)

### Test Results

![q3](./images/q3.png)

**Operations:** 64  
**Formula:** n³ = 4³ = 64

### Operation Count Table

| Matrix Size | Operations | Expected (n³) | Match |
|-------------|------------|---------------|-------|
| 4×4         | 64         | 64            | ✓     |
| 2×2         | 8          | 8             | ✓     |
| 8×8         | 512        | 512           | ✓     |

### Analysis
The operation count matches the theoretical O(n³) complexity. For an n×n matrix, exactly n³ multiplications are performed. Doubling the matrix size increases operations by a factor of 8.

---

## Q4: Strassen's Matrix Multiplication

### Objective
Implement Strassen's algorithm and compare with classical multiplication.

### Algorithm
Strassen's method divides matrices into quadrants and uses 7 recursive multiplications instead of 8:
- M1 = (A11 + A22) × (B11 + B22)
- M2 = (A21 + A22) × B11
- M3 = A11 × (B12 - B22)
- M4 = A22 × (B21 - B11)
- M5 = (A11 + A12) × B22
- M6 = (A21 - A11) × (B11 + B12)
- M7 = (A12 - A22) × (B21 + B22)

Time Complexity: O(n^2.807)



### Test Results

#### Test Matrices (4×4)

![q4](./images/q4.png)


### Comparison Table

| Matrix Size | Classical Operations | Strassen Operations | Difference | Savings % |
|-------------|---------------------|---------------------|------------|-----------|
| 2×2         | 8                   | 7                   | 1          | 12.5%     |
| 4×4         | 64                  | 49                  | 15         | 23.4%     |
| 8×8         | 512                 | 343                 | 169        | 33.0%     |
| 16×16       | 4096                | 2401                | 1695       | 41.4%     |

### Comparison Graph
![Classical vs Strassen](./images/q4_graph.png)

*Graph comparing operation counts*

### Analysis
Strassen's algorithm shows better performance for larger matrices due to its O(n^2.807) complexity compared to classical O(n³). However, for small matrices, the overhead of recursive calls may make classical multiplication faster in practice.

---

## Overall Conclusions

### Q1 - Prime Testing
The optimized prime testing algorithm demonstrates the significant impact of algorithmic improvements. By reducing the search space from n to √n, we achieve substantial performance gains, especially for large numbers.

### Q2 - Merge Sort
Merge sort maintains consistent O(n log n) performance across all input types, making it a reliable sorting algorithm. Unlike algorithms like quicksort that can degrade to O(n²), merge sort guarantees good performance.

### Q3 - Matrix Multiplication
Classical matrix multiplication has O(n³) complexity, which becomes impractical for large matrices. The cubic growth in operations necessitates more efficient algorithms for real-world applications.

### Q4 - Strassen's Algorithm
Strassen's divide-and-conquer approach achieves better asymptotic complexity than classical multiplication. The trade-off between fewer multiplications and more additions becomes favorable as matrix size increases.

---

## Key Learnings

1. Algorithm optimization can dramatically reduce computational complexity
2. Step counting helps verify theoretical complexity analysis
3. Different input types can affect algorithm performance differently
4. Asymptotic complexity becomes more important as problem size grows
5. Sometimes simpler algorithms are better for small inputs due to overhead

---

## Graphs and Tables Summary

All programs were tested with various input sizes and the results confirm the theoretical time complexities:

- Prime testing: Optimized method is faster by factor of √n
- Merge sort: Consistent O(n log n) for all cases
- Matrix multiplication: Classical O(n³) vs Strassen O(n^2.807)
