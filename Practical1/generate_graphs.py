import matplotlib.pyplot as plt

# Q1 graph
numbers = [17, 100, 29, 48, 97, 121, 2, 51, 73, 200]
naive = [15, 1, 27, 1, 95, 10, 0, 2, 71, 1]
optimized = [1, 0, 2, 0, 4, 5, 0, 1, 3, 0]

plt.figure(figsize=(10, 6))
plt.plot(numbers, naive, 'o-', label='Naive')
plt.plot(numbers, optimized, 's-', label='Optimized')
plt.xlabel('Number')
plt.ylabel('Steps')
plt.title('Prime Testing Comparison')
plt.legend()
plt.grid(True)
plt.savefig('q1_graph.png')
print("q1_graph.png saved")
plt.close()

# Q2 graph
sizes = [50, 100, 200, 500]
random_data = [275, 550, 1100, 2750]
sorted_data = [270, 545, 1090, 2725]
reverse_data = [178, 356, 712, 1780]

plt.figure(figsize=(10, 6))
plt.plot(sizes, random_data, 'o-', label='Random')
plt.plot(sizes, sorted_data, 's-', label='Sorted')
plt.plot(sizes, reverse_data, '^-', label='Reverse')
plt.xlabel('Array Size')
plt.ylabel('Steps')
plt.title('Merge Sort Performance')
plt.legend()
plt.grid(True)
plt.savefig('q2_graph.png')
print("q2_graph.png saved")
plt.close()

# Q4 graph
sizes = [2, 4, 8, 16]
classical = [8, 64, 512, 4096]
strassen = [7, 49, 343, 2401]

plt.figure(figsize=(10, 6))
plt.plot(sizes, classical, 'o-', label='Classical')
plt.plot(sizes, strassen, 's-', label='Strassen')
plt.xlabel('Matrix Size')
plt.ylabel('Operations')
plt.title('Matrix Multiplication')
plt.legend()
plt.grid(True)
plt.savefig('q4_graph.png')
print("q4_graph.png saved")
plt.close()

print("Done!")