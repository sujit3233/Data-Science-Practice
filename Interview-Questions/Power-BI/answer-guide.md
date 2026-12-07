# Power BI — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What is Power BI?

A business intelligence platform for connecting, transforming, modeling, visualizing and sharing data.

## Q02 — Power Query versus DAX?

Power Query transforms data during import or refresh; DAX defines calculations evaluated in the semantic model.

## Q03 — Calculated column versus measure?

Calculated columns are computed per row and generally stored; measures evaluate dynamically in filter context.

## Q04 — What is a star schema?

A central fact table relates to dimension tables containing descriptive attributes, typically using one-to-many relationships.

## Q05 — What are row context and filter context?

Row context identifies the current row in an expression; filter context defines the subset visible to a calculation.

## Q06 — What does CALCULATE do?

It evaluates an expression in modified filter context and can perform context transition when row context exists.

## Q07 — Compare SUM and SUMX.

SUM adds a column; SUMX iterates over a table and sums an expression evaluated for each row.

## Q08 — Why create a dedicated date table?

A consistent date dimension supports grouping, relationships and time-intelligence calculations using a contiguous date range.

## Q09 — Import versus DirectQuery?

Import stores data in the model for fast local querying; DirectQuery queries the source during interactions and depends more on source performance and limitations.

## Q10 — What is row-level security?

Model roles restrict which rows a user can see based on filters and assigned identities; test roles and permissions.

## Q11 — How would you optimize a slow report?

Use a clean model, reduce unnecessary columns and cardinality, inspect DAX and visuals, use Performance Analyzer, and check source latency.

## Q12 — Why might a total differ from the sum of displayed rows?

Measures are reevaluated in the total filter context; ratios, distinct counts and other non-additive measures may not sum row values.
