"""AI-assisted Python revision using synthetic packing orders."""


def plan_boxes(items, capacity):
    """Return full boxes, leftover items and total boxes required."""
    if type(items) is not int or type(capacity) is not int:
        raise TypeError("Use whole-number counts")
    if items < 0 or capacity <= 0:
        raise ValueError("Items must be nonnegative and capacity must be positive")

    full, leftover = divmod(items, capacity)
    total = full + (1 if leftover else 0)
    return full, leftover, total


if __name__ == "__main__":
    assert 15 // 4 == 3
    assert bool(-5) is True
    assert bool("False") is True

    for items, capacity, expected in [
        (15, 4, (3, 3, 4)),
        (16, 4, (4, 0, 4)),
        (0, 4, (0, 0, 0)),
        (1, 4, (0, 1, 1)),
    ]:
        result = plan_boxes(items, capacity)
        assert result == expected
        print(items, "items ->", result)

    for items, capacity, error in [
        (-1, 4, ValueError),
        (10, 0, ValueError),
        (10, -2, ValueError),
        (True, 4, TypeError),
        (10, "4", TypeError),
    ]:
        try:
            plan_boxes(items, capacity)
        except error:
            continue
        raise AssertionError(f"Expected {error.__name__} for {items}, {capacity}")
