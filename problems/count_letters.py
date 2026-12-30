def count_letters(text):
    m = {}

    for n in text:
        if n in m:
            m[n] += 1
        else:
            m[n] = 1

    return m


if __name__ == "__main__":
    print(count_letters("hello"))  # {'h': 1, 'e': 1, 'l': 2, 'o': 1}
    print(count_letters(""))  # {}
