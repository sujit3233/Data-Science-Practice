# Skill and scholarship check

Core Python · Unit 03 · Logical operators

Write `eligible(knows_python, knows_sql, percentage)` before opening the checker. The first two arguments are booleans and the third is a number from 0 to 100.

A candidate qualifies if they know both Python and SQL or score at least 80 percent. Return a boolean using one logical expression without `if`, `else` or `eval()`.

## Check your reasoning

Run `python3 practice.py` in this folder to predict each result. To check your own function, put these lines below its definition in a separate file in the same folder and run that file.

```python
from practice import check

print(check(eligible))
```

An empty list means all eight results match. Otherwise, review the listed case numbers, starting at 1. Check whether one skill alone is enough below 80 and what happens at exactly 80.

The AI-assisted checker uses four assigned examples and four extra synthetic cases. It checks results and boolean types only. Review the expression separately for the coding constraints.
