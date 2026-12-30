def unique_in_order(names):
    m = {}
    for name in names:
        if name in m:
            continue
        else:
            m[name] = 1
    new_names = []
    for k, v in m.items():
        new_names.append(k)
    return new_names


if __name__ == "__main__":
    waiting = ["Sara", "Ali", "Mona", "Ali"]
    print(unique_in_order(waiting))  # ['Sara', 'Ali', 'Mona']
    print(waiting)  # the original list does not change
