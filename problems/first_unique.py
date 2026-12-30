def first_unique(s):
    map_of_char = {}
    for ch in s:
        if ch in map_of_char:
            map_of_char[ch] += 1
        else:
            map_of_char[ch] = 1

    unique = ""
    for k, v in map_of_char.items():
        if v == 1:
            unique = k
            break

    for n in range(len(s)):
        if s[n] == unique:
            return n
    return -1


if __name__ == "__main__":
    print(first_unique("hello"))  # 0
    print(first_unique("aabbc"))  # 4
    print(first_unique("aabb"))  # -1
