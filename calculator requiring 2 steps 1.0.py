a = float(input())
d = input()
b = float(input())
e = input()
c = float(input())

if d == "+":
    if e == "+":
        print(a + b + c)
    elif e == "-":
        print(a + b - c)
    elif e == "*":
        print(a + b * c)
    elif e == "/":
        if c == 0:
            print("Ошибка ввода. На 0 делить нельзя!")
        else:
            print(a + b / c)
    elif e == "**":
        print(a + b ** c)
if d == "-":
    if e == "+":
        print(a - b + c)
    elif e == "-":
        print(a - b - c)
    elif e == "*":
        print(a - b * c)
    elif e == "/":
        if c == 0:
            print("Ошибка ввода. На 0 делить нельзя!")
        else:
            print(a - b / c)
    elif e == "**":
        print(a - b ** c)
if d == "*":
    if e == "+":
        print(a * b + c)
    elif e == "-":
        print(a * b - c)
    elif e == "*":
        print(a * b * c)
    elif e == "/":
        if c == 0:
            print("Ошибка ввода. На 0 делить нельзя!")
        else:
            print(a * b / c)
    elif e == "**":
        print(a * b ** c)
if d == "/":
    if b == 0:
        print("Ошибка ввода. На 0 делить нельзя!")
    else:
        if e == "+":
            print((a / b) + c)
        elif e == "-":
            print((a / b) - c)
        elif e == "*":
            print((a / b) * c)
        elif e == "/":
            if c == 0:
                print("Ошибка ввода. На 0 делить нельзя!")
            else:
                print((a / b) / c)
        elif e == "**":
            print(a / (b ** c))
if d == "**":
    if e == "+":
        print(a ** b + c)
    elif e == "-":
        print(a ** b - c)
    elif e == "*":
        print(a ** b * c)
    elif e == "/":
        if c == 0:
            print("Ошибка ввода. На 0 делить нельзя!")
        else:
            print(a ** b / c)
    elif e == "**":
        print(a ** b ** c)