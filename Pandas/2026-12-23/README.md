# Inventory value by brand

AI-assisted revision using the synthetic [22 December sample](../2026-12-22/).

**Exercise** — Rank brands by the value of their stock at MRP. Show units and value for each brand, flag missing quantities, and verify that the brand totals add up to ₹213,787.

Try it before opening the [worked example](practice.py). Run `python3 practice.py` in this folder with pandas installed.

## Check your answer

Brand A has two products. Count the duplicate mouse record once. Multiply each price by its own quantity before grouping.

| Product | Units | MRP | Value |
| --- | ---: | ---: | ---: |
| Mouse | 35 | 799 | 27,965 |
| Watch | 20 | 2,999 | 59,980 |
| **Brand A** | **55** | | **87,945** |

Product 2 has an unknown quantity, so the total covers only known stock. A quantity of zero is valid. The extra test checks that a missing brand label still contributes to the total through `dropna=False`.
