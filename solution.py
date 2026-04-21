def add(a, b):
    """Return the sum of a and b."""
    return a + b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print(add(1, 2))       # 3
    print(add(-1, 5))      # 4
    print(multiply(3, 4))  # 12
    print(multiply(-2, 5)) # -10
    print(divide(10, 2))   # 5.0
    print(divide(7, 2))    # 3.5
