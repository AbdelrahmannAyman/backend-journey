def min_max(numbers):
    if not numbers:
        return None
    biggest = numbers[0]
    smallest = numbers[0]
    for n in numbers:
        if n > biggest:
            biggest = n
        elif n < smallest:
            smallest = n
    return smallest, biggest


def count_different(emails):
    return len(set(emails))


def even_squares(nums):
    new_nums = []
    for n in nums:
        if n % 2 == 0:
            new_nums.append(n ** 2)
    return new_nums


def long_names(names):
    return [name.upper() for name in names if len(name) > 3]


if __name__ == "__main__":
    print(min_max([8, 1, -3]))  # (-3, 8)
    print(min_max([5]))  # (5, 5)
    print(min_max([]))  # None
    print(count_different(["a@m.com", "b@m.com", "a@m.com"]))  # 2
    print(even_squares([1, 2, 3, 4]))  # [4, 16]
    print(long_names(["ali", "sara", "mona"]))  # ['SARA', 'MONA']
