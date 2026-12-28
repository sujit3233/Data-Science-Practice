"""AI-assisted self-check for the assigned operator trace. Try it on paper first."""


def trace(start):
    a = start
    a += 5
    a *= 2
    a -= 10
    return (
        a,
        a >= 20 and a < 30,
        a == 20 or a == 50,
        not (a == 20),
    )


def check_predictions(predictions):
    """Report only the line numbers to revisit. Compare printed text exactly."""
    expected = trace(10)
    if len(predictions) != len(expected):
        raise ValueError("Enter one prediction for each of the four lines.")
    return [
        line
        for line, (guess, value) in enumerate(zip(predictions, expected), start=1)
        if guess.strip() != str(value)
    ]


if __name__ == "__main__":
    guesses = [input(f"Prediction for line {i}: ") for i in range(1, 5)]
    retry = check_predictions(guesses)
    if retry:
        print("Revisit lines", *retry)
    else:
        print("All four match. Explain each result aloud in English.")
