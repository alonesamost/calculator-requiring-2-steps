import tkinter as tk
def calculate():
    try:
        a = float(entry_a.get())
        d = operator_d.get()
        b = float(entry_b.get())
        e = operator_e.get()
        c = float(entry_c.get())

        if d == "+":
            if e == "+":
                result = a + b + c
            elif e == "-":
                result = a + b - c
            elif e == "*":
                result = a + b * c
            elif e == "/":
                if c == 0:
                    result = "Ошибка ввода. На 0 делить нельзя!"
                else:
                    result = a + b / c
            elif e == "**":
                result = a + b ** c
        elif d == "-":
            if e == "+":
                result = a - b + c
            elif e == "-":
                result = a - b - c
            elif e == "*":
                result = a - b * c
            elif e == "/":
                if c == 0:
                    result = "Ошибка ввода. На 0 делить нельзя!"
                else:
                    result = a - b / c
            elif e == "**":
                result = a - b ** c
        elif d == "*":
            if e == "+":
                result = a * b + c
            elif e == "-":
                result = a * b - c
            elif e == "*":
                result = a * b * c
            elif e == "/":
                if c == 0:
                    result = "Ошибка ввода. На 0 делить нельзя!"
                else:
                    result = a * b / c
            elif e == "**":
                result = a * b ** c
        elif d == "/":
            if b == 0:
                result = "Ошибка ввода. На 0 делить нельзя!"
            else:
                if e == "+":
                    result = (a / b) + c
                elif e == "-":
                    result = (a / b) - c
                elif e == "*":
                    result = (a / b) * c
                elif e == "/":
                    if c == 0:
                        result = "Ошибка ввода. На 0 делить нельзя!"
                    else:
                        result = (a / b) / c
                elif e == "**":
                    result = a / (b ** c)
        elif d == "**":
            if e == "+":
                result = a ** b + c
            elif e == "-":
                result = a ** b - c
            elif e == "*":
                result = a ** b * c
            elif e == "/":
                if c == 0:
                    result = "Ошибка ввода. На 0 делить нельзя!"
                else:
                    result = a ** b / c
            elif e == "**":
                result = a ** b ** c
        label_result.config(text=str(result))
    except:(
        label_result.config(text="Пожалуйста, введите корректные числа."))

root = tk.Tk()
root.title("калькулятор в 2 действия")

label_a = tk.Label(root, text="Введите переменную a:")
label_a.pack()
entry_a = tk.Entry(root)
entry_a.pack()

label_d = tk.Label(root, text="Введите оператор d:")
label_d.pack()
operator_d = tk.Entry(root)
operator_d.pack()

label_b = tk.Label(root, text="Введите переменную b:")
label_b.pack()
entry_b = tk.Entry(root)
entry_b.pack()

label_e = tk.Label(root, text="Введите оператор e:")
label_e.pack()
operator_e = tk.Entry(root)
operator_e.pack()

label_c = tk.Label(root, text="Введите переменную c:")
label_c.pack()
entry_c = tk.Entry(root)
entry_c.pack()

button_calculate = tk.Button(root, text="Вычислить", command=calculate)
button_calculate.pack()

label_result = tk.Label(root, text="Результат")
label_result.pack()

root.mainloop()