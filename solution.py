def add(a: int | float, b: int | float) -> int | float:
    return a + b


def multiply(a: int | float, b: int | float) -> int | float:
    return a * b


def divide(a: int | float, b: int | float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print(add(2, 3))       # 5
    print(add(1.5, 2))     # 3.5
    print(multiply(3, 4))  # 12
    print(multiply(2.5, 4))  # 10.0
    print(divide(10, 2))   # 5.0
    print(divide(7, 2))    # 3.5
