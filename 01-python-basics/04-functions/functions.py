def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def total(*args, discount=None):
    result = 0
    for n in args:
        result += n
    if discount:
        return result - (result * discount / 100)
    return result


if __name__ == "__main__":
    print(safe_divide(10, 2))  # 5.0
    print(safe_divide(10, 0))  # None
    print(total(10, 20, 30))  # 60
    print(total(100, 100, discount=20))  # 160.0
    print(total())  # 0
