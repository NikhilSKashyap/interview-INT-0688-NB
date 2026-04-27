def add(a, b):
    return a + b


def mul(a, b):
    if b < 0:
        a, b = -a, -b
    c = 0
    for i in range(b):
        c = c + a
    return c


if __name__ == "__main__":
    print(add(2, 3))  # 5
    print(mul(3, 4))  # 12
