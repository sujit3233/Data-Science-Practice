"""AI-assisted output prediction and salary correction. Run with Python 3."""

# Predict each result before running. Containers test their length.
for value, expected in [
    (0, False), (1, True), (-10, True), ("", False), ("False", True),
    ("0", True), ([], False), ([False], True), (None, False),
]:
    print(repr(value), "->", bool(value))
    assert bool(value) is expected

# Reassignment binds the name to a different object.
reading = "10.5"
assert type(reading) is str
reading = float(reading)
assert type(reading) is float

# / divides, // rounds down, % gives the remainder, ** raises to a power.
# The final two predictions are guided answers for further practice.
assert 10 / 3 == 3 + 1 / 3
assert 10 // 3 == 3
assert -10 // 3 == -4
assert 17 % 5 == 2
assert 3 ** 4 == 81
print(10 / 3, 10 // 3, -10 // 3, 17 % 5, 3 ** 4)

# Synthetic pay amounts. Divide by the count of observations.
salaries = [30000, 32000, 35000, 38000, 45000]
total = sum(salaries)
average = total / len(salaries) if salaries else None
assert (total, average) == (180000, 36000.0)
print(total, average)
