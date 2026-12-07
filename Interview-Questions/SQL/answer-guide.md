# SQL — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What is SQL, and how is it different from MySQL?

SQL is a language for working with relational data; MySQL is a relational database management system that implements SQL.

## Q02 — What is a primary key versus a foreign key?

A primary key uniquely identifies a row and cannot be NULL. A foreign key references an eligible key in another or the same table and enforces referential integrity.

## Q03 — What is the difference between WHERE and HAVING?

WHERE filters input rows before grouping. HAVING filters groups after aggregation.

## Q04 — Explain INNER JOIN versus LEFT JOIN.

INNER JOIN returns matching rows. LEFT JOIN also retains unmatched left-side rows, filling right-side columns with NULL.

## Q05 — How do COUNT(*), COUNT(column) and COUNT(DISTINCT column) differ?

They count rows, non-NULL column values and distinct non-NULL values, respectively.

## Q06 — What happens if NOT IN contains a NULL?

A comparison can become UNKNOWN and exclude expected rows. Use NOT EXISTS with an appropriate correlated condition when the intended meaning is no matching row.

## Q07 — How do ROW_NUMBER, RANK and DENSE_RANK differ?

ROW_NUMBER assigns unique sequential numbers; RANK shares ranks for ties and leaves gaps; DENSE_RANK shares ranks without gaps. Add a deterministic tie-breaker to ROW_NUMBER when needed.

## Q08 — What is a CTE, and is it always faster than a subquery?

A common table expression names a query for use in a statement. Its execution depends on the optimizer and dialect; it is not inherently faster.

## Q09 — Explain DELETE, TRUNCATE and DROP in MySQL.

DELETE removes selected rows and is transactional with a transactional engine. TRUNCATE removes all rows via DDL and causes an implicit commit. DROP removes the table itself.

## Q10 — Explain indexes and ACID.

Indexes help locate rows but consume storage and add write overhead. ACID means atomicity, consistency, isolation and durability.

## Q11 — How do you find the second-highest distinct salary?

Use a distinct salary ordered descending with LIMIT 1 OFFSET 1, excluding NULL, or DENSE_RANK in a subquery. Decide what to return when fewer than two distinct salaries exist.

## Q12 — What is the logical order of a typical SELECT query?

Conceptually FROM/JOIN, WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT; window evaluation has its own stage after grouping and HAVING. Physical execution may differ.
