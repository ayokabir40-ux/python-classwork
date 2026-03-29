import tkinter as tk
from tkinter import ttk
import pymysql
from tkinter import *
from tkinter import font

def calculate_total():
    try:
        amount = float(amount_entry.get())
        duration = int(duration_combobox.get())
        interest_rate = 0.25
        total_amount = amount + (amount * interest_rate * duration)
        total_label.config(text=f"Repay Amount: {total_amount:.2f}", fg='black', bg='purple')
        

        explanation_label.config(text=f"For easy payment you are to pay N{total_amount/duration:.2f} per year or N{total_amount/(duration*12):.2f} per month.", fg='black', bg='purple')
        explanation_label3.config(text=f"Whichever is easier for your broke self. Note that this is excluding any penalties for late payment.", fg='black', bg='purple')
        insert_to_db()
    except ValueError:
        total_label.config(text="Check you entered correct values.", bg='purple')


def insert_to_db():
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
        y = 'INSERT INTO loanapp(name, amount, Gender, Duration) VALUES(%s, %s, %s, %s)'
        values = (
            name_entry.get(),
            amount_entry.get(),
            gender_combobox.get(),
            duration_combobox.get()
        )
        curr.execute(y, values)
        conn.commit()
        print("Data inserted successfully!")
    except Exception as e:
        print("Error occurred:", e)
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()


top = tk.Tk()
top.geometry("640x320")
top.title("Loan App For Brokies")
top.configure(bg="purple")

# Title
App_title = tk.Label(top, text="Borrow money TODAY for a less bright TOMORROW", bg="purple", font=("Sans Serif", 15, "bold"))
App_title.grid(row=0, column=1)

# Name Entry
name_label = tk.Label(top, text="Name:", padx=5, pady=5, bg="purple", font=("Segoe UI", 10, "bold"))
name_label.grid(row=1, column=0, sticky="w")
name_entry = tk.Entry(top, bg="white", fg="black", font=7)
name_entry.grid(row=1, column=1, sticky="w")

# Amount Entry
amount_label = tk.Label(top, text="Amount:", padx=5, pady=5, bg="purple", font=("Segoe UI", 10, "bold"))
amount_label.grid(row=2, column=0, sticky="w")
amount_entry = tk.Entry(top, bg="white", fg="black", font=7)
amount_entry.grid(row=2, column=1, sticky="w")

# Gender Selection
gender_label = tk.Label(top, text="Gender:", padx=5, pady=5, bg="purple", font=("Segoe UI", 10, "bold"))
gender_label.grid(row=3, column=0, sticky="w")
gender_combobox = ttk.Combobox(top, values=["MALE", "FEMALE", "TRANSGENDER", "SHEMALE", "HEFEMALE", "OTHERS"])
gender_combobox.grid(row=3, column=1, sticky="w")

# Duration Selection
duration_label = tk.Label(top, text="Duration (Years):", padx=5, pady=5, bg="purple", font=("Segoe UI", 10, "bold"))
duration_label.grid(row=4, column=0, sticky="w")
duration_combobox = ttk.Combobox(top, values=[1, 2, 3, 4, 5])
duration_combobox.grid(row=4, column=1, sticky="w")

# Calculate Button
calculate_button = tk.Button(top, text="Calculate Total", bg="red", command=calculate_total, font=("Segoe UI", 10, "bold"), padx=5, pady=5)
calculate_button.grid(row=5, column=1, columnspan=2)

# Total Amount Label
total_label = tk.Label(top, text="",)
total_label.grid(row=6, columnspan=2)

explanation_label = tk.Label(top, text="")
explanation_label.grid(row=7, column=0, columnspan=2, sticky="w")

explanation_label3 = tk.Label(top, text="",)
explanation_label3.grid(row=8, column=0, columnspan=2, sticky="w")

top.mainloop()