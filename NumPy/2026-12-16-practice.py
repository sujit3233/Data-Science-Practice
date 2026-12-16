"""Five assigned practice questions with AI-assisted reference solutions.
Attempt independently before reading solutions. Requires NumPy.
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
print("All reference assertions passed.")
