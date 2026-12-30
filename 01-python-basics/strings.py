def change_separator(text: str):
    t = text.split(',')
    o = t[0]
    for c in range(0, len(t)):
        if 0 == c:
            continue
        else:
            o += f"-{t[c]}"
    return o


if __name__ == "__main__":
    print(change_separator("ali,sara,mona"))  # ali-sara-mona
    print(change_separator("ali"))  # ali
