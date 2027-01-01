# Loan eligibility and monthly savings

Core Python · Arithmetic, comparisons and logical operators  
AI-assisted practice with synthetic cases and fictional lending rules.

## Try it first

Read monthly salary, monthly expenses and a credit score as whole numbers. Calculate savings by subtracting expenses from salary. Print the savings and a single Boolean showing whether **all three** requirements hold.

- Salary is at least ₹25,000.
- Savings are at least ₹10,000.
- Credit score is at least 700.

Use arithmetic and comparisons without `if`, `else` or `eval()`. Assume valid numeric input. Before running your program, predict what happens if expenses exceed salary.

## Test inputs

| Case | Salary (₹) | Expenses (₹) | Score |
| --- | ---: | ---: | ---: |
| 1 | 25000 | 15000 | 700 |
| 2 | 24999 | 14999 | 700 |
| 3 | 25000 | 15001 | 700 |
| 4 | 25000 | 15000 | 699 |
| 5 | 40000 | 23000 | 750 |
| 6 | 30000 | 32000 | 720 |

<details>
<summary>Check your results after attempting all six cases</summary>

| Case | Savings (₹) | Eligible |
| --- | ---: | --- |
| 1 | 10000 | True |
| 2 | 10000 | False |
| 3 | 9999 | False |
| 4 | 10000 | False |
| 5 | 17000 | True |
| 6 | -2000 | False |

Case 1 meets every cutoff exactly. If it fails, check whether you used a strict comparison. In case 2, salary and expenses both fall by ₹1, so savings stay the same. This isolates the salary rule. Cases 3 and 4 isolate the savings and score rules. Case 6 shows why keeping the sign of the savings matters.

</details>

## Interview follow-up

Why change two inputs in case 2? Predict which requirements would fail if you reduced only the salary in case 1 by ₹1.
