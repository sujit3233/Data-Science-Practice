"""AI-assisted academy review. Both Q21 exercises use synthetic data."""
import numpy as np

# Test 1. arange excludes the upper endpoint.
a = np.arange(10, 101, 10)
print(a, a.shape, a.size, a.dtype)
print(a.sum(), a.mean(), a.max(), a.min(), a[a > 50])
assert a.shape == (10,) and a.size == 10
assert (a.sum(), a.mean(), a.max(), a.min()) == (550, 55, 100, 10)
assert a[a > 50].tolist() == [60, 70, 80, 90, 100]

# Test 2. Measure the original sales before applying a minimum.
sales = np.array([1200, 2500, 1800, 3200, 1500, 4000, 2800, 900, 3500, 2100])
mean, median = sales.mean(), np.median(sales)
above = sales[sales > mean]
adjusted = sales.copy()
adjusted[adjusted < 1500] = 1500
print(mean, median, above)
print(adjusted, adjusted.sum())
assert (mean, median) == (2350, 2300)
assert above.tolist() == [2500, 3200, 4000, 2800, 3500]
assert sales.sum() == 23500 and adjusted.sum() == 24400
