from tkinter import *

window = Tk()
window.title("Calculator")
window.geometry('360x640')
window.resizable(False, False)
window.config(background="white")

# Entry widget (use black text for visibility)
display = Entry(window, font=("arial", 40, "bold"), fg="black", bg="white", bd=0, justify=RIGHT)
display.grid(row=0, column=0, columnspan=4, rowspan=4, sticky="nsew")

window.grid_rowconfigure(0, weight=1)
for i in range(1, 9):
    window.grid_rowconfigure(i, weight=1)
for j in range(4):
    window.grid_columnconfigure(j, weight=1)

def button_click(number):
    current_text = display.get()
    display.delete(0, END)
    display.insert(0, current_text + number)

def button_clear():
    display.delete(0, END)

def button_backspace():
    current_text = display.get()
    display.delete(0, END)
    display.insert(0, current_text[:-1])

def button_add():
    first_number = display.get()
    global f_num
    global math_operation
    math_operation = "addition"
    f_num = float(first_number)
    display.delete(0, END)

def button_subtract():
    first_number = display.get()
    global f_num
    global math_operation
    math_operation = "subtraction"
    f_num = float(first_number)
    display.delete(0, END)

def button_multiply():
    first_number = display.get()
    global f_num
    global math_operation
    math_operation = "multiplication"
    f_num = float(first_number)
    display.delete(0, END)

def button_divide():
    first_number = display.get()
    global f_num
    global math_operation
    math_operation = "division"
    f_num = float(first_number)
    display.delete(0, END)

def button_modulus():
    first_number = display.get()
    global f_num
    global math_operation
    math_operation = "modulus"
    f_num = float(first_number)
    display.delete(0, END)

def button_dot():
    current_text = display.get()
    if '.' not in current_text.split()[-1]:
        display.insert(END, '.')

def button_equal():
    second_number = display.get()
    display.delete(0, END)
    try:
        if math_operation == "addition":
            display.insert(0, f_num + float(second_number))
        elif math_operation == "subtraction":
            display.insert(0, f_num - float(second_number))
        elif math_operation == "multiplication":
            display.insert(0, f_num * float(second_number))
        elif math_operation == "division":
            display.insert(0, f_num / float(second_number))
        elif math_operation == "modulus":
            display.insert(0, f_num % float(second_number))
    except Exception:
        display.insert(0, "Error")

# Row 1 (function row)
Button(window, text="C", font=60, command=button_clear).grid(row=4, column=0, sticky="nsew")
Button(window, text="/", font=60, command=button_divide).grid(row=4, column=1, sticky="nsew")
Button(window, text="x", font=60, command=button_multiply).grid(row=4, column=2, sticky="nsew")
Button(window, text="del", font=60, command=button_backspace).grid(row=4, column=3, sticky="nsew")

# Row 2
Button(window, text="7", font=60, command=lambda: button_click("7")).grid(row=5, column=0, sticky="nsew")
Button(window, text="8", font=60, command=lambda: button_click("8")).grid(row=5, column=1, sticky="nsew")
Button(window, text="9", font=60, command=lambda: button_click("9")).grid(row=5, column=2, sticky="nsew")
Button(window, text="-", font=60, command=button_subtract).grid(row=5, column=3, sticky="nsew")

# Row 3
Button(window, text="4", font=60, command=lambda: button_click("4")).grid(row=6, column=0, sticky="nsew")
Button(window, text="5", font=60, command=lambda: button_click("5")).grid(row=6, column=1, sticky="nsew")
Button(window, text="6", font=60, command=lambda: button_click("6")).grid(row=6, column=2, sticky="nsew")
Button(window, text="+", font=60, command=button_add).grid(row=6, column=3, sticky="nsew")

# Row 4
Button(window, text="1", font=60, command=lambda: button_click("1")).grid(row=7, column=0, sticky="nsew")
Button(window, text="2", font=60, command=lambda: button_click("2")).grid(row=7, column=1, sticky="nsew")
Button(window, text="3", font=60, command=lambda: button_click("3")).grid(row=7, column=2, sticky="nsew")
Button(window, text="=", font=60, command=button_equal).grid(row=7, column=3, rowspan=2, sticky="nsew")

# Row 5
Button(window, text="%", font=60, command=button_modulus).grid(row=8, column=0, sticky="nsew")
Button(window, text="0", font=60, command=lambda: button_click("0")).grid(row=8, column=1, sticky="nsew")
Button(window, text=".", font=60, command=button_dot).grid(row=8, column=2, sticky="nsew")

window.mainloop()