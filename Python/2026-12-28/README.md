# Predict four Python outputs

Assigned revision with an AI-assisted [self-check](practice.py). Independent attempt pending.

## First try it on paper

Track the value of `a` after each assignment. Predict all four printed lines before running anything. Give one reason in English for each prediction.

```python
a = 10
a += 5
a *= 2
a -= 10
print(a)
print(a >= 20 and a < 30)
print(a == 20 or a == 50)
print(not (a == 20))
```

## Check your predictions

Run `python3 practice.py` from this folder. Enter each prediction as Python would print it, without quotes. The checker tells you which lines to revisit while keeping the answers hidden.

| Line | Interview prompt |
| --- | --- |
| 1 | Which value does each augmented assignment use? |
| 2 | Which endpoint is included, and when can Python skip the second comparison? |
| 3 | How many comparisons need to be true for `or` to succeed? |
| 4 | Which expression does `not` reverse? |

If several lines differ, revisit the arithmetic first. All three comparisons use the same final value.
