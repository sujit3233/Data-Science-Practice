# NumPy — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What is a NumPy ndarray?

A multidimensional array of elements with a common dtype, supporting efficient vectorized numerical operations.

## Q02 — How is NumPy different from a Python list?

Arrays generally store homogeneous data and support vectorized elementwise operations; lists are general-purpose heterogeneous containers.

## Q03 — Explain shape, ndim, size and dtype.

Shape is the size along each axis, ndim is the number of axes, size is the total element count, and dtype describes stored element types.

## Q04 — What is broadcasting?

NumPy compares dimensions from the right; each pair must match or have size 1. Compatible arrays are conceptually expanded without manually duplicating values.

## Q05 — What is vectorization?

Expressing operations over arrays instead of explicit Python loops, often using compiled numerical routines.

## Q06 — What does axis=0 mean for a 2D sum?

It reduces the row axis, returning one sum per column. axis=1 reduces columns and returns row sums.

## Q07 — How do reshape and flatten differ?

reshape changes shape if the element count is compatible and may return a view or copy. flatten returns a one-dimensional copy.

## Q08 — What is the difference between a view and a copy?

A view shares underlying data; a copy has independent data. Basic slicing usually produces views, while advanced indexing produces copies.

## Q09 — How should missing numeric values be handled?

Inspect missingness, use compatible floating arrays with NaN when appropriate, and use nan-aware functions or a documented imputation method.

## Q10 — Compare A*B and A@B.

For ndarrays, * is elementwise multiplication; @ performs matrix multiplication under compatible dimensions.

## Q11 — Why use a seeded random generator?

It makes generated sequences reproducible under the same implementation and settings; use np.random.default_rng(seed).

## Q12 — How do you avoid dividing by zero when standardizing?

Check standard deviations before division and define a policy for constant features, for example assigning standardized values of zero.
