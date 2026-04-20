def add(a: int | float, b: int | float) -> int | float:
    return a + b


if __name__ == "__main__":
    print(add(2, 3))    # 5
    print(add(1.5, 2))  # 3.5
