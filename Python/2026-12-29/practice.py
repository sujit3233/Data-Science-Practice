"""AI-assisted practice on list identity. Predict each round before checking."""


def compare(left, right):
    return left == right, left is right


def rounds():
    a = [1, 2]
    b = a
    c = [1, 2]
    yield "a = [1, 2], b = a, c = [1, 2]", compare(a, b) + compare(a, c)

    b.append(3)
    yield "b.append(3)", compare(a, b) + compare(a, c)

    b = a.copy()
    yield "b = a.copy()", compare(a, b) + compare(a, c)


def read_guesses(text):
    tokens = text.lower().split()
    if len(tokens) != 4 or any(t not in ("true", "false") for t in tokens):
        raise ValueError("Enter four True or False values separated by spaces.")
    return tuple(t == "true" for t in tokens)


def main():
    expressions = ("a == b", "a is b", "a == c", "a is c")
    for step, expected in rounds():
        print(step)
        print(" | ".join(expressions))
        while True:
            try:
                guesses = read_guesses(input("Predictions: "))
            except ValueError as error:
                print(error)
                continue
            retry = [expr for expr, guess, actual in zip(expressions, guesses, expected)
                     if guess != actual]
            if not retry:
                break
            print("Revisit", ", ".join(retry))
    print("All rounds matched. Explain why copying changed the result.")


if __name__ == "__main__":
    main()
