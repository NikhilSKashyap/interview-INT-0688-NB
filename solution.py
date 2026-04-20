def divide(a, b):
    """Divide a by b.

    Args:
        a: The dividend.
        b: The divisor.

    Returns:
        The result of a / b as a float.

    Raises:
        ZeroDivisionError: If b is zero.

    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(-9, 3)
        -3.0
        >>> divide(1, 0)
        Traceback (most recent call last):
            ...
        ZeroDivisionError: divisor cannot be zero
    """
    if b == 0:
        raise ZeroDivisionError("divisor cannot be zero")
    return a / b


if __name__ == "__main__":
    print(divide(10, 2))    # 5.0
    print(divide(-9, 3))    # -3.0
    try:
        divide(1, 0)
    except ZeroDivisionError as e:
        print(f"Caught: {e}")
