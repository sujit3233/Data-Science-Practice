# 27 December | Operators and conditions

AI-assisted revision notes and checks for the [existing practicals](practice.py). The tests check program behavior. They do not measure independent mastery.

Run `python3 practice.py` for sample answers or `python3 practice.py 2` to enter attendance and marks. Run `python3 operator_checks.py` for eight tests. Only the Python standard library is needed.

## Unit 3 · Seven operator groups

| Group | Example | What to notice |
| --- | --- | --- |
| Arithmetic | `2 ** 3 ** 2` | Powers group from the right, giving 512. |
| Assignment | `salary += 5000` | Add the raise to the current salary. |
| Comparison | `marks >= 40` | The cutoff itself qualifies. |
| Logical | `attendance >= 75 and marks >= 40` | Both conditions must hold. |
| Membership | `skill in skills.split()` | Match a full token so that Py does not match Python. |
| Identity | `award is None` | Distinguish missing data from a known zero. |
| Bitwise | `5 & 3` | Compare corresponding binary digits. |

### Why does 5 & 3 give 1?

| Bit weight | 4 | 2 | 1 |
| --- | ---: | ---: | ---: |
| 5 | 1 | 0 | 1 |
| 3 | 0 | 1 | 1 |
| AND | 0 | 0 | 1 |

Only the ones column has two set bits. In contrast, the expression `5 and 3` returns 3 because 5 is truthy, so Python evaluates and returns the second operand.

For guided review, OR keeps bits present in either operand, XOR keeps bits present in exactly one, and NOT flips bits. With Python integers, `~5` equals `-5 - 1`. Shifting 5 left by one gives 10, and shifting right by one gives 2.

### Billing correction

Use meaningful names such as `price`, `quantity` and `discount_percent`. Convert whole-number input with `int()`. Avoid `eval()` because it can execute expressions. The current command-line exercises assume valid integer text. A decimal or blank input would need separate handling.

### Interview checks

- **When should I use identity?** Use `is None` for a missing value. Compare numeric or string values with `==`. Object reuse can make identity comparisons misleading.
- **Why check salary before division?** With a zero salary, the percentage is undefined. A guard lets the report show expenses and savings without dividing by zero.

## Unit 4 · Boundary cases

Check the valid range before applying the pass mark. Otherwise 101 could pass. Try 39 and 40, then 100 and 101. For salary parity, a remainder of zero after division by two means even.

The [test file](operator_checks.py) also checks the discount calculation, exact eligibility cutoffs, partial skill names, the 20% savings goal and zero salary.
