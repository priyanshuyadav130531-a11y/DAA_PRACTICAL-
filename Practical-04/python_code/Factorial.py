# Python Program — Factorial using Iterative & Recursive Method

import time


# Factorial using iterative method
def factorial_iterative(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


# Factorial using recursive method
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial_recursive(n - 1)


# Taking input from user
n = int(input("Enter a number: "))

# Iterative method
start_time = time.perf_counter()
iterative_result = factorial_iterative(n)
iterative_time = time.perf_counter() - start_time

# Recursive method
start_time = time.perf_counter()
recursive_result = factorial_recursive(n)
recursive_time = time.perf_counter() - start_time


# Displaying results
print("\n--- Factorial Results ---")
print("Number:", n)

print("\nIterative Method:")
print("Factorial =", iterative_result)
print("Time Taken =", iterative_time, "seconds")

print("\nRecursive Method:")
print("Factorial =", recursive_result)
print("Time Taken =", recursive_time, "seconds")


# Comparing execution time
print("\n--- Time Analysis ---")

if iterative_time < recursive_time:
    print("Iterative method is faster.")
elif recursive_time < iterative_time:
    print("Recursive method is faster.")
else:
    print("Both methods took almost the same time.")