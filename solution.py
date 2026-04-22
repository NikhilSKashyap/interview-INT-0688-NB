def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def main():
    """Get two numbers from the user and print their product."""
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Result: {multiply(a, b)}")


if __name__ == "__main__":
    main()
