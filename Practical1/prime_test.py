import math

def naive_prime(n):
    steps = 0
    if n < 2:
        return False, steps
    
    for i in range(2, n):
        steps += 1
        if n % i == 0:
            return False, steps
    return True, steps

def optimized_prime(n):
    steps = 0
    if n < 2:
        return False, steps
    if n == 2:
        return True, steps
    if n % 2 == 0:
        return False, steps
    
    limit = int(math.sqrt(n)) + 1
    for i in range(3, limit, 2):
        steps += 1
        if n % i == 0:
            return False, steps
    return True, steps

def sieve(n):
    if n < 2:
        return []
    
    prime = [True] * (n + 1)
    prime[0] = False
    prime[1] = False
    p = 2
    
    while p * p <= n:
        if prime[p]:
            for i in range(p * p, n + 1, p):
                prime[i] = False
        p += 1
    
    result = []
    for i in range(n + 1):
        if prime[i]:
            result.append(i)
    return result

print("Prime Number Testing")
print("-" * 50)

nums = []
print("Enter 10 numbers:")
for i in range(10):
    n = int(input(f"{i+1}. "))
    nums.append(n)

print("\nResults:")
print(f"{'Number':<10} {'Naive':<12} {'Optimized':<12} {'N Steps':<10} {'O Steps'}")
print("-" * 60)

for n in nums:
    r1, s1 = naive_prime(n)
    r2, s2 = optimized_prime(n)
    
    print(f"{n:<10} {'Prime' if r1 else 'Not':<12} {'Prime' if r2 else 'Not':<12} {s1:<10} {s2}")

print("\n--- Sieve (optional) ---")
ch = input("Find primes up to a number? (y/n): ")
if ch == 'y':
    limit = int(input("Limit: "))
    primes = sieve(limit)
    print("Primes:", primes)
    print("Count:", len(primes))

# naive is O(n) - checks every number from 2 to n-1
# optimized is O(sqrt n) - only checks up to square root
# for big numbers optimized is way faster
# sieve is good when we need all primes up to n
