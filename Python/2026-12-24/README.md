# Bank withdrawals with dictionaries

AI-assisted Core Python revision using synthetic data.

## Exercise

Given two dictionaries keyed by account ID, update the original balances in place. Accept only positive whole-rupee requests for existing accounts with enough funds. Return separate dictionaries for successful and failed requests plus the total amount withdrawn.

| Account | Opening balance | Request | Closing balance |
| --- | ---: | ---: | ---: |
| 101 | 25,000 | 5,000 | 20,000 |
| 102 | 12,000 | 15,000 | 12,000 |
| 103 | 5,000 | 2,000 | 3,000 |
| 104 | 40,000 | 10,000 | 30,000 |
| 105 | 18,000 | 8,000 | 10,000 |

Account 102 is short by ₹3,000. Reject the entire request. The four accepted requests total ₹25,000, matching the drop in combined balances from ₹100,000 to ₹75,000.

## Check your work

Run `python3 practice.py` in this folder. The [worked example](practice.py) includes assertions for an exact-balance withdrawal, invalid amounts, an unknown account and empty input.

**Interview question** — How would you handle two withdrawals from the same account? A dictionary keeps one value per key. Use a list of requests and process them in order against the updated balance. Record each result separately.
