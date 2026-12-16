# NumPy — 16 December 2026

Kiran Academy session record, reconstructed from lecture screenshots and same-day practice questions. Personal mastery is not yet verified. See [runnable class examples](2026-12-16-classwork.py), [practice questions and reference solutions](2026-12-16-practice.py), and [daily progress](../Daily-Progress/2026-12-16-numpy.md).

## Fundamentals
NumPy (Numerical Python) supports multidimensional arrays and vectorized numerical operations. Import with `import numpy as np`.

| Concept | Example | Meaning |
|---|---|---|
| 1D | np.array([1, 2, 3, 4]) | shape (4,) |
| 2D | np.array([[1, 2], [3, 4]]) | rows and columns, shape (2, 2) |
| 3D | np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]]) | two 2D blocks, shape (2, 2, 2) |
| shape | a.shape | length along each axis |
| size | a.size | total elements |
| ndim | a.ndim | number of dimensions |
| dtype | a.dtype | element data type |

## Array creation
- `np.zeros((2,3,2))`: 3D array containing 12 zeros.
- `np.ones((2,4), dtype=int)`: 2 by 4 integer array of ones.
- `np.full((3,2), 8)`: 3 by 2 array filled with 8.
- `np.eye(4)`: 4 by 4 identity matrix (default floating-point).
- `np.arange(5,21,1)`: integers 5 through 20; stop excluded.
- `np.linspace(0,100,20)`: 20 equally spaced values, both endpoints included by default; covered in today's practice questions.

## Arithmetic
For a1 = [1,2,3,4] and a2 = [11,22,33,44], corresponding elements are operated on:
- Addition: [12,24,36,48]
- Subtraction: [-10,-20,-30,-40]
- Division: approximately [0.09090909,0.09090909,0.09090909,0.09090909]
- Multiplication: [11,44,99,176]

## Aggregation and statistics
For a1 = [1,2,3,4], sum = 10, max = 4, min = 1, mean = 2.5, population standard deviation = approximately 1.118034.
Mean is the sum divided by the number of elements. Standard deviation measures dispersion around the mean; NumPy defaults to ddof=0. Low spread means low standard deviation; identical values have zero standard deviation.
The screenshot displays an inconsistent standalone output of 4 below the statistics cell; the expected values above are calculated for the stated array, not claimed as the screenshot's actual outputs.

For np.sum((a1,a2), axis=0), the result is [12,24,36,48]. As a same-day explanation, axis=1 yields [10,110]. For 2D arrays, axis=0 reduces rows and axis=1 reduces columns.

## Reshape and stacking
- Eight values reshaped to (4,2) form four rows and two columns.
- Twelve values reshaped to (3,2,2) form three blocks of two rows and two columns.
- Reshape preserves element count; incompatible shapes raise ValueError.
- vstack((a1,a2)) produces shape (2,4).
- hstack((a1,a2)) produces shape (8,) for these 1D inputs.

## Product billing
MRP [500,600,1000,120,560] multiplied element-wise by quantity [2,3,4,1,6] gives [1000,1800,4000,120,3360].
Additional reference analysis: total 10280, average 2056, maximum 4000, minimum 120, quantity total 16. Synthetic classroom example.

## Revision
Use the existing [beginner question bank](beginner.md) for further practice. Relevant IDs: NUMPY-001, 002, 004, 005, 006 (some tasks in these IDs go beyond today's session). Do not check them off until independently solved.
