def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("b must not be zero")
    return a / b


def parse_expr(s: str) -> float:
    """Evaluate 'a+b' or 'a/b' with two numbers."""
    for op, fn in (("+", add), ("/", divide)):
        if op in s:
            left, right = s.split(op, 1)
            return fn(float(left), float(right))
    raise ValueError(f"unsupported expression: {s!r}")
