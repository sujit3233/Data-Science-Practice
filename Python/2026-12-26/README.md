# How many boxes do we need?

AI-assisted revision with synthetic orders. The output predictions are practice prompts. The packing problem is a worked extension.

## Predict and explain in English

Revisit the [remainder and exponent examples](../2026-12-25/evening_revision.py) for `17 % 5` and `3 ** 4`. Then predict `15 // 4`, `bool(-5)` and `bool("False")`.

<details>
<summary>Check the reasoning</summary>

- Four fits into fifteen three whole times. Floor division gives 3.
- Negative five is nonzero, so its truth value is True.
- The text "False" has five characters. Every nonempty string is truthy.

</details>

## Apply the operators

Write a function that returns full boxes, items left over and boxes needed. Reject negative item counts, capacities below one and non-integer inputs, including booleans.

With 15 items and space for 4 per box, three full boxes hold 12 items. The remaining 3 items need one extra box. With 16 items the fourth box is full and no extra box is needed.

**Interview prompt** — Why can a condition use the remainder directly?

A zero remainder is false, so the existing full boxes suffice. A positive remainder is true, so we add one box. The built-in `divmod` gives both the quotient and remainder in one call.

Run `python3 practice.py` here to check the [reference solution](practice.py) against four valid orders and five invalid inputs.
