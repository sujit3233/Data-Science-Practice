"""Twenty assigned questions with reviewed and AI-assisted reference solutions.
All 20 worked through on 16 December 2026; see daily progress for assistance levels.
Requires NumPy.
"""
import numpy as np

# Q1. Create an array from 10 to 50 with step size 5.
a = np.arange(10, 51, 5)
print("Q1:", a)
assert np.array_equal(a, [10, 15, 20, 25, 30, 35, 40, 45, 50])

# Q2. Create a 1D array containing 12,25,37,48,56,69,74,85.
# Print its shape, size, dimension, and data type.
a = np.array([12, 25, 37, 48, 56, 69, 74, 85])
print("Q2:", a.shape, a.size, a.ndim, a.dtype)
assert a.shape == (8,) and a.size == 8 and a.ndim == 1
assert np.issubdtype(a.dtype, np.integer)

# Q3. Create arrays of 10 zeros, 8 ones, and 6 elements filled with 5.
a = np.zeros(10, dtype=int)
b = np.ones(8, dtype=int)
c = np.full(6, 5)
print("Q3:", a, b, c, sep="\n")
assert a.size == 10 and np.all(a == 0)
assert b.size == 8 and np.all(b == 1)
assert c.size == 6 and np.all(c == 5)

# Q4. Create 20 equally spaced values between 0 and 100.
a = np.linspace(0, 100, 20)
print("Q4:", a)
assert a.size == 20 and a[0] == 0 and a[-1] == 100
assert np.allclose(np.diff(a), 100 / 19)

# Q5. Create a 4 x 4 identity matrix.
a = np.eye(4, dtype=int)
print("Q5:", a, sep="\n")
assert np.array_equal(a, [[1,0,0,0], [0,1,0,0], [0,0,1,0], [0,0,0,1]])

# Section 2: Indexing and slicing
# Q6. First three, last four, and every second element.
arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
print("Q6:", arr[:3], arr[-4:], arr[::2], sep="\n")
assert np.array_equal(arr[:3], [10, 20, 30])
assert np.array_equal(arr[-4:], [70, 80, 90, 100])
assert np.array_equal(arr[::2], [10, 30, 50, 70, 90])

# Q7. First row, last column, and center element.
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Q7:", arr[0, :], arr[:, -1], arr[1, 1], sep="\n")
assert np.array_equal(arr[0, :], [10, 20, 30])
assert np.array_equal(arr[:, -1], [30, 60, 90])
assert arr[1, 1] == 50

# Q8. Reverse without a loop.
arr = np.array([5, 10, 15, 20, 25, 30])
print("Q8:", arr[::-1])
assert np.array_equal(arr[::-1], [30, 25, 20, 15, 10, 5])

# Q9. Select values greater than 50.
arr = np.array([15, 65, 25, 80, 45, 95, 35, 70])
print("Q9:", arr[arr > 50])
assert np.array_equal(arr[arr > 50], [65, 80, 95, 70])

# Q10. Replace negative values with zero without a loop.
arr = np.array([10, -5, 20, -15, 30, -25, 40])
arr[arr < 0] = 0
print("Q10:", arr)
assert np.array_equal(arr, [10, 0, 20, 0, 30, 0, 40])

# Section 3: Mathematical and statistical operations
# Q11. Sum, mean, median, min, max and population standard deviation.
arr = np.array([12, 18, 25, 30, 35, 40, 45, 55])
print("Q11:", arr.sum(), arr.mean(), np.median(arr),
      arr.min(), arr.max(), arr.std(), sep="\n")
assert arr.sum() == 260 and arr.mean() == np.median(arr) == 32.5
assert arr.min() == 12 and arr.max() == 55
assert np.isclose(arr.std(), 13.313526955694348)

# Q12. Element-wise arithmetic.
a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])
print("Q12:", a+b, a-b, a*b, a/b, sep="\n")
assert np.array_equal(a+b, [12, 24, 35, 48])
assert np.array_equal(a-b, [8, 16, 25, 32])
assert np.array_equal(a*b, [20, 80, 150, 320])
assert np.allclose(a/b, [5, 5, 6, 5])

# Q13. Index positions of min and max.
arr = np.array([45, 12, 89, 34, 67, 23, 95, 56])
print("Q13:", arr.argmin(), arr.argmax())
assert arr.argmin() == 1 and arr.argmax() == 6

# Q14. Ascending and descending sort, without Python sorted().
print("Q14:", np.sort(arr), np.sort(arr)[::-1], sep="\n")
assert np.array_equal(np.sort(arr), [12, 23, 34, 45, 56, 67, 89, 95])
assert np.array_equal(np.sort(arr)[::-1], [95, 89, 67, 56, 45, 34, 23, 12])

# Q15. Axis-based aggregations.
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
print("Q15:", arr.sum(axis=1), arr.sum(axis=0),
      arr.mean(axis=1), arr.max(axis=0), sep="\n")
assert np.array_equal(arr.sum(axis=1), [60, 150, 240])
assert np.array_equal(arr.sum(axis=0), [120, 150, 180])
assert np.allclose(arr.mean(axis=1), [20, 50, 80])
assert np.array_equal(arr.max(axis=0), [70, 80, 90])

# Section 4: Reshaping and combining arrays
# Q16. Reshape 1..24 into 4 x 6.
arr = np.arange(1, 25).reshape(4, 6)
print("Q16:", arr, sep="\n")
assert arr.shape == (4, 6) and np.array_equal(arr.ravel(), np.arange(1, 25))

# Q17. Flatten and ravel.
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Q17:", arr.flatten(), arr.ravel(), sep="\n")
assert np.array_equal(arr.flatten(), np.arange(1, 10))
assert np.array_equal(arr.ravel(), np.arange(1, 10))

# Q18. Horizontal and vertical stacking.
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print("Q18:", np.hstack((a, b)), np.vstack((a, b)), sep="\n")
assert np.array_equal(np.hstack((a, b)), [[1, 2, 5, 6], [3, 4, 7, 8]])
assert np.array_equal(np.vstack((a, b)), [[1, 2], [3, 4], [5, 6], [7, 8]])

# Q19. Split 16 elements into four equal parts.
arr = np.arange(1, 17)
parts = np.split(arr, 4)
print("Q19:", parts)
assert len(parts) == 4 and np.array_equal(np.array(parts), np.arange(1, 17).reshape(4, 4))

# Q20. Matrix, diagonal, trace and transpose.
arr = np.arange(1, 26).reshape(5, 5)
print("Q20:", arr, arr.diagonal(), np.trace(arr), arr.transpose(), sep="\n")
assert np.array_equal(arr.diagonal(), [1, 7, 13, 19, 25])
assert np.trace(arr) == 65
assert np.array_equal(arr.T[0], [1, 6, 11, 16, 21])

print("All reference assertions passed.")
