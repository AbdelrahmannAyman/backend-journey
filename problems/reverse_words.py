def reverse_words(text):
    text = text.split()
    return " ".join(text[::-1])


if __name__ == "__main__":
    print(reverse_words("i love python"))  # python love i
    print(reverse_words("  hello   world "))  # world hello
