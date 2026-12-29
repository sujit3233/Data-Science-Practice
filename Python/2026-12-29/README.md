# List equality and identity

Interview prompt with an AI-assisted interactive exercise. Independent attempt pending.

**Explain in English** how `==` and `is` differ when two lists contain the same values. Predict the first row before running the program. The next two rounds extend the [earlier comparison example](../2026-12-27/practice.py) by changing a list and then rebinding a name.

| Step, in order | a == b | a is b | a == c | a is c |
| --- | --- | --- | --- | --- |
| Set `a = [1, 2]`, `b = a`, `c = [1, 2]` | ? | ? | ? | ? |
| Run `b.append(3)` | ? | ? | ? | ? |
| Run `b = a.copy()` | ? | ? | ? | ? |

Run [practice.py](practice.py) with `python3 practice.py` from this folder. Enter four space-separated Boolean values per round. The program identifies expressions to retry.

<details>
<summary>Review after predicting</summary>

For lists, equality compares corresponding elements in order. Identity checks whether both names refer to the same object. Assignment makes b another name for a, so appending through b changes the list seen through a. The separate list c stays unchanged.

The final assignment binds b to a new outer list with the same contents as a. A shallow copy still shares references to nested elements. Here the elements are immutable integers.

**Follow-up** — If you now append 4 to b, which names show the new element? Explain why the answer differs from the previous append.

</details>
