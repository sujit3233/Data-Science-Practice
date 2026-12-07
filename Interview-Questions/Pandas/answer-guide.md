# Pandas — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What are Series and DataFrame?

Series is a labeled one-dimensional array; DataFrame is a two-dimensional labeled tabular structure with potentially different column dtypes.

## Q02 — Compare loc and iloc.

loc selects by labels or aligned Boolean masks; iloc selects by integer positions. Label slices may include the endpoint, while positional slices exclude it.

## Q03 — How do you inspect a new dataset?

Check shape, head, dtypes, info, summary statistics, missingness, uniqueness and the meaning of keys before transforming it.

## Q04 — How do isna, dropna and fillna differ?

isna detects missing values; dropna removes rows or columns according to rules; fillna replaces missing values using a chosen value or method.

## Q05 — What is groupby?

It splits data into groups, applies an operation such as aggregation, and combines results.

## Q06 — Compare merge, join and concat.

merge combines tables using keys; join commonly uses indexes; concat stacks or aligns objects along an axis.

## Q07 — What is a many-to-many merge risk?

Matching duplicated keys on both sides can multiply rows and inflate totals. Validate cardinality and reconcile row counts and totals.

## Q08 — What is the difference between pivot and pivot_table?

pivot requires unique index-column pairs; pivot_table aggregates duplicates using a chosen aggregation function.

## Q09 — Compare map and apply.

Series.map maps values through a function or mapping; apply performs a function over Series values or DataFrame axes. Prefer vectorized built-ins when suitable.

## Q10 — What is SettingWithCopy or chained assignment risk?

Chained assignment can fail to modify the intended object. Use direct .loc assignment on the intended DataFrame, or explicitly make a copy.

## Q11 — How would you handle duplicate order IDs?

Distinguish exact duplicate rows from valid line items and conflicting records; investigate key semantics before dropping anything.

## Q12 — How do you process a dataset too large for memory?

Read selected columns with suitable dtypes and chunks, aggregate incrementally, or use a database or out-of-core engine; verify results against control totals.
