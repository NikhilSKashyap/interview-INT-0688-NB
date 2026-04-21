def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print(divide(10, 2))   # 5.0
    print(divide(7, 3))    # 2.333...
