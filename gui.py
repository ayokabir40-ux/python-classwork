from tkinter import *

top = Tk()
top.geometry("250x320")
top.title("Simple Calculator")

# Entry widget spans all 4 columns
entry = Entry(top)
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)


def button_click(number):
    current_text = entry.get()
    entry.delete(0, END)
    entry.insert(0, current_text + number)

def button_clear():
    entry.delete(0, END)    

def button_backspace():
    current_text = entry.get()
    entry.delete(0, END)
    entry.insert(0, current_text[:-1])

def button_add ():
    first_number = entry.get()
    global f_num
    global math_operation
    math_operation = "addition"
    f_num = float(first_number)
    entry.delete(0, END)

def button_subtract():
    first_number = entry.get()
    global f_num
    global math_operation
    math_operation = "subtraction"
    f_num = float(first_number)
    entry.delete(0, END)

def button_multiply():
    first_number = entry.get()
    global f_num
    global math_operation
    math_operation = "multiplication"
    f_num = float(first_number)
    entry.delete(0, END)

def button_divide():
    first_number = entry.get()
    global f_num
    global math_operation
    math_operation = "division"
    f_num = float(first_number)
    entry.delete(0, END) 

def button_modulus():
    first_number = entry.get()
    global f_num
    global math_operation
    math_operation = "modulus"
    f_num = float(first_number)
    entry.delete(0, END)         


def button_equal():
    second_number = entry.get()
    entry.delete(0, END)
    if math_operation == "addition":
        entry.insert(0, f_num + float(second_number))
    if math_operation == "subtraction":
        entry.insert(0, f_num - float(second_number))
    if math_operation == "multiplication":
        entry.insert(0, f_num * float(second_number))
    if math_operation == "division":
        entry.insert(0, f_num / float(second_number))
    if math_operation == "modulus":
        entry.insert(0, f_num % float(second_number))


# Button definitions (4x4 grid)
Button(top, text="C", command=button_clear).grid(row=1, column=0)
Button(top, text="/", command=button_divide).grid(row=1, column=1)
Button(top, text="*", command=button_multiply).grid(row=1, column=2)
Button(top, text="🔙", command=button_backspace).grid(row=1, column=3)

Button(top, text="7", command=lambda: button_click("7")).grid(row=2, column=0)
Button(top, text="8", command=lambda: button_click("8")).grid(row=2, column=1)
Button(top, text="9", command=lambda: button_click("9")).grid(row=2, column=2)
Button(top, text="-", command=button_subtract).grid(row=2, column=3)

Button(top, text="4", command=lambda: button_click("4")).grid(row=3, column=0)
Button(top, text="5", command=lambda: button_click("5")).grid(row=3, column=1)
Button(top, text="6", command=lambda: button_click("6")).grid(row=3, column=2)
Button(top, text="+", command=button_add).grid(row=3, column=3)

Button(top, text="1", command=lambda: button_click("1")).grid(row=4, column=0)
Button(top, text="2", command=lambda: button_click("2")).grid(row=4, column=1)
Button(top, text="3", command=lambda: button_click("3")).grid(row=4, column=2)
Button(top, text="=", command=button_equal).grid(row=4, column=3, rowspan=2)

Button(top, text="%", command=button_modulus).grid(row=5, column=0)
Button(top, text="0", command=lambda: button_click("0")).grid(row=5, column=1)
Button(top, text=".", command=lambda: button_click(".")).grid(row=5, column=2)


top.mainloop()
