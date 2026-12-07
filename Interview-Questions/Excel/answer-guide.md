# Excel — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What is the difference between relative and absolute cell references?

A1 changes when copied; $A$1 stays fixed. $A1 and A$1 fix one dimension.

## Q02 — Compare COUNT, COUNTA and COUNTBLANK.

COUNT counts numeric cells; COUNTA counts nonempty values; COUNTBLANK counts blank cells, including cells evaluating to an empty string.

## Q03 — What is SUMIFS used for?

It adds values that meet multiple criteria, for example total sales for a city and month.

## Q04 — Compare VLOOKUP and XLOOKUP.

VLOOKUP searches the first column of its range and uses a column index; XLOOKUP uses explicit lookup and return arrays, supports either direction and defaults to exact match.

## Q05 — What is INDEX/MATCH?

MATCH locates a value's relative position; INDEX retrieves the result at a specified position. Use exact MATCH with 0 where needed.

## Q06 — What does IFERROR do?

It returns a fallback if the evaluated expression yields an error; avoid masking unexpected data-quality issues.

## Q07 — What is a PivotTable?

An interactive summary that groups and aggregates tabular data by dimensions.

## Q08 — How do you remove duplicate records responsibly?

Identify the correct key and investigate conflicting rows before using Remove Duplicates or Power Query.

## Q09 — What is Power Query?

A repeatable import and data-transformation tool that can refresh source data using recorded steps.

## Q10 — How do you analyze month-over-month growth?

Calculate (current-prior)/prior and define a blank or other meaningful policy for zero or unavailable prior values.

## Q11 — What are dynamic arrays?

In supported versions, formulas such as FILTER and UNIQUE return results that spill into neighboring cells.

## Q12 — How do you validate a dashboard?

Reconcile totals to raw data, check filters and dates, verify formulas, confirm refresh status and review missing or duplicate records.
