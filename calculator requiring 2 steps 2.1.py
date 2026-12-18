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

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        label_result.config(text=str(result))
    except:(
        label_result.config(text="Пожалуйста, введите корректные числа."))

root = tk.Tk()
root.title("калькулятор в 2 действия")
root.configure(bg="light grey")

root.resizable(False, False)
root.minsize(600, 550)
root.maxsize(600, 550)

frame = tk.Frame(root, bg="light grey")
frame.pack(expand=True)

label_a = tk.Label(frame, text="Введите переменную:", font=("Times New Roman", 18), bg="light grey")
label_a.grid(row=0, column=0, padx=3, pady=(3, 0))
entry_a = tk.Entry(frame, font=("Times New Roman", 18), width=40, justify="center")
entry_a.grid(row=1, column=0, padx=3, pady=1)

label_d = tk.Label(frame, text="Введите действие:", font=("Times New Roman", 18), bg="light grey")
label_d.grid(row=2, column=0, padx=3, pady=(3, 0))
operator_d = tk.Entry(frame, font=("Times New Roman", 18), width=40, justify="center")
operator_d.grid(row=3, column=0, padx=3, pady=1)

label_b = tk.Label(frame, text="Введите переменную:", font=("Times New Roman", 18), bg="light grey")
label_b.grid(row=4, column=0, padx=3, pady=(3, 0))
entry_b = tk.Entry(frame, font=("Times New Roman", 18), width=40, justify="center")
entry_b.grid(row=5, column=0, padx=3, pady=1)

label_e = tk.Label(frame, text="Введите действие:", font=("Times New Roman", 18), bg="light grey")
label_e.grid(row=6, column=0, padx=3, pady=(3, 0))
operator_e = tk.Entry(frame, font=("Times New Roman", 18), width=40, justify="center")
operator_e.grid(row=7, column=0, padx=3, pady=1)

label_c = tk.Label(frame, text="Введите переменную:", font=("Times New Roman", 18), bg="light grey")
label_c.grid(row=8, column=0, padx=3, pady=(3, 0))
entry_c = tk.Entry(frame, font=("Times New Roman", 18), width=40, justify="center")
entry_c.grid(row=9, column=0, padx=3, pady=1)

button_calculate = tk.Button(frame, text="Вычислить", command=calculate, font=("Times New Roman", 18), width=20)
button_calculate.grid(row=10, column=0, pady=3)

label_result = tk.Label(frame, text="Результат", font=("Times New Roman", 18), width=40, bg="light grey")
label_result.grid(row=11, column=0, pady=1)

root.mainloop()