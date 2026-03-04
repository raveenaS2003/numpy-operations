import numpy as np


a = np.array([10, 20, 30, 40, 50])
b = np.array([1, 2, 3, 4, 5])

print("Array A:", a)
print("Array B:", b)

print("\n--- Arithmetic Operations ---")

print("Addition (A + B):", a + b)
print("Subtraction (A - B):", a - b)
print("Multiplication (A * B):", a * b)
print("Division (A / B):", a / b)
print("Power (A ** 2):", a ** 2)
print("Modulus (A % B):", a % b)


print("\n--- Statistical Operations ---")

print("Mean of A:", np.mean(a))
print("Median of A:", np.median(a))
print("Standard Deviation of A:", np.std(a))
print("Variance of A:", np.var(a))
print("Minimum value in A:", np.min(a))
print("Maximum value in A:", np.max(a))
print("Sum of A:", np.sum(a))