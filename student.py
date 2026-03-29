import tkinter as tk
from tkinter import ttk
import pymysql
from tkinter import *
from tkinter import messagebox

def insert_to_db(name, Department, level):
    conn = None
    try:
        conn = pymysql.connect(
            host='127.0.0.1',
            user='root',
            passwd='Ayokabir1*&',
            database='classwork',
            port=3306
        )
        curr = conn.cursor()
        y = 'INSERT INTO student(name, Department, level) VALUES(%s, %s, %s)'
        values = (
            name_entry.get(),
            Department_entry.get(),
            level_entry.get()
        )
        curr.execute(y, values)
        conn.commit()
        messagebox.showinfo(title="Data inserted", message= "Data inserted successfully!")
    except Exception as err:
        messagebox.showerror("Error", f" could not insert data: {err}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()

def submit():
    name_val = name_entry.get()
    department_val = Department_entry.get()
    level_val = level_entry.get()
    if name_val and department_val and level_val:
        insert_to_db(name_val, department_val, level_val)
        name_entry.delete(0, tk.END)
        Department_entry.delete(0, tk.END)
        level_entry.delete(0, tk.END)
    else:
        messagebox.showerror("Error, All fields required")

parent = tk.Tk()
parent.title("My SQLdata")


# Name Entry
name_label = Label(parent, text="Name:")
name_label.grid(row=0, column=0)
name_entry = Entry(parent)
name_entry.grid(row=0, column=1, sticky="w")

# department Entry
Department_label = Label(parent, text="Department:")
Department_label.grid(row=1, column=0)
Department_entry = Entry(parent)
Department_entry.grid(row=1, column=1)

# level Selection
level_label = Label(parent, text="Level:")
level_label.grid(row=2, column=0)
level_entry = Entry(parent)
level_entry.grid(row=2, column=1)

submit_button = Button(parent, text="Submit",command=submit, bg="white", fg="red")
submit_button.grid(row=4, columnspan=2)


parent.mainloop()
