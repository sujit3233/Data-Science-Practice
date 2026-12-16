"""Classroom examples reconstructed from 16 December screenshots.
Additional same-day explanations are labeled. Run: python 2026-12-16-classwork.py
Requires NumPy. This is reference classwork, not independently verified student work.
"""
import numpy as np

print("Array dimensions and attributes")
a = np.array([1, 2, 3, 4])
b = np.array([[1, 2, 3], [4, 5, 6]])
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
for arr in (a, b, c):
    print(arr, "\nshape:", arr.shape, "size:", arr.size,
          "ndim:", arr.ndim, "dtype:", arr.dtype)

print("\nArray creation")
print(np.zeros((2, 3, 2)))
print(np.ones((2, 4), dtype=int))
print(np.full((3, 2), 8))
print(np.eye(4))
print(np.arange(5, 21, 1))

print("\nElement-wise arithmetic")
a1 = np.array([1, 2, 3, 4])
a2 = np.array([11, 22, 33, 44])
print(a1 + a2)
print(a1 - a2)
print(a1 / a2)
print(a1 * a2)

print("\nAggregation")
print("Sum:", a1.sum())
print("Maximum:", a1.max())
print("Minimum:", a1.min())
print("Mean:", a1.mean())
print("Population standard deviation:", a1.std())
print("Axis 0:", np.sum((a1, a2), axis=0))
# Additional explanation from the same day.
print("Axis 1:", np.sum((a1, a2), axis=1))
for values in ([28, 29, 30, 31, 32], [10, 20, 30, 40, 50]):
    arr = np.array(values)
    print(values, "mean:", arr.mean(), "std:", arr.std())

print("\nReshape")
print(np.array([11, 22, 33, 44, 55, 66, 77, 88]).reshape(4, 2))
print(np.array([11, 22, 33, 44, 55, 66, 77, 88, 11, 22, 44, 55]).reshape(3, 2, 2))

print("\nStacking")
print(np.vstack((a1, a2)))
print(np.hstack((a1, a2)))

print("\nProduct billing")
mrp = np.array([500, 600, 1000, 120, 560])
qnt = np.array([2, 3, 4, 1, 6])
total_amount = mrp * qnt
print(total_amount)
# Additional reference analysis.
print("Total revenue:", total_amount.sum())
print("Highest amount:", total_amount.max())
print("Lowest amount:", total_amount.min())
print("Average amount:", total_amount.mean())
print("Total quantity:", qnt.sum())
