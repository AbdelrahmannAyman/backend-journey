def sort_products(products):
    return sorted(products, key=lambda product: product[1], reverse=True)


def sort_students(students):
    return sorted(students, key=lambda student: student["grade"])


def passed_names(students):
    students = sorted(students, key=lambda student: student['grade'], reverse=True)
    new_students = []
    for student in students:
        if student["grade"] >= 50:
            new_students.append(student["name"])
    return new_students


if __name__ == "__main__":
    students = [
        {"name": "Ali", "grade": 80},
        {"name": "Omar", "grade": 40},
        {"name": "Mona", "grade": 50},
    ]
    print(sort_products([("shirt", 300), ("shoes", 900), ("bag", 500)]))
    print(sort_students(students))
    print(passed_names(students))  # ['Ali', 'Mona']
