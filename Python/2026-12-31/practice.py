"""AI-assisted checker for the assigned scholarship exercise.

Write your own function first, then pass it to check() from a local file.
"""

CASES = [
    (True, True, 65, True),
    (True, False, 85, True),
    (False, False, 70, False),
    (False, False, 80, True),
    # Extra checks for partial skills and the lower side of the boundary.
    (True, False, 79, False),
    (False, True, 79, False),
    (False, True, 80, True),
    (True, True, 0, True),
]


def check(eligible):
    """Return failed case numbers. Require actual booleans, including for False."""
    failed = []
    for number, (python, sql, percentage, expected) in enumerate(CASES, 1):
        actual = eligible(python, sql, percentage)
        if actual is not expected:
            failed.append(number)
    return failed


def predict(python, sql, percentage):
    print(f"Python={python}, SQL={sql}, percentage={percentage}")
    answers = {"true": True, "false": False}
    while True:
        answer = input("Eligible? True or False: ").strip().lower()
        if answer in answers:
            return answers[answer]
        print("Enter True or False.")


if __name__ == "__main__":
    print("Cases to revisit (empty means all matched):", check(predict))
