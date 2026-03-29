import tkinter as tk
from tkinter import ttk


def calculate_total():
    try:
        amount = float(amount_entry.get())
        duration = int(duration_combobox.get())
        interest_rate = 0.25
        total_amount = amount + (amount * interest_rate * duration)
        total_label.config(text=f"Repay Amount: {total_amount:.2f}", fg='black')
        explanation_label.config(
            text=f"For easy payment you are to pay N{total_amount/duration:.2f} per year or N{total_amount/(duration*12):.2f} per month.",
            fg='black'
        )
        explanation_label3.config(
            text="Whichever is easier for your broke self. Note that this is excluding any penalties for late payment.",
            fg='black'
        )
        
    except ValueError:
        total_label.config(text="Check you entered correct values.")

top = tk.Tk()
top.geometry("700x300")
top.title("Loan App For Brokies")
top.configure(bg="red")

# Name Entry
name_label = tk.Label(top, text="Name:", bg="red", fg="black")
name_label.grid(row=0, column=0, sticky="w")
name_entry = tk.Entry(top, bg="white", fg="black")
name_entry.grid(row=0, column=1, sticky="w")

# Amount Entry
amount_label = tk.Label(top, text="Amount:", bg="red", fg="black")
amount_label.grid(row=1, column=0, sticky="w")
amount_entry = tk.Entry(top, bg="white", fg="black")
amount_entry.grid(row=1, column=1, sticky="w")

# Gender Selection
gender_label = tk.Label(top, text="Gender:", bg="red", fg="black")
gender_label.grid(row=2, column=0, sticky="w")
gender_combobox = ttk.Combobox(top, values=["MALE", "FEMALE", "TRANSGENDER", "SHEMALE", "HEFEMALE", "OTHERS"])
gender_combobox.grid(row=2, column=1, sticky="w")

# Duration Selection
duration_label = tk.Label(top, text="Duration (Years):", bg="red", fg="black")
duration_label.grid(row=3, column=0, sticky="w")
duration_combobox = ttk.Combobox(top, values=[1, 2, 3, 4, 5])
duration_combobox.grid(row=3, column=1, sticky="w")

# Calculate Button
calculate_button = tk.Button(top, text="Calculate Total", command=calculate_total, bg="white", fg="red")
calculate_button.grid(row=4, columnspan=2)

# Total Amount Label
total_label = tk.Label(top, text="", bg="red", fg="white")
total_label.grid(row=5, columnspan=2)

explanation_label = tk.Label(top, text="", bg="red", fg="white")
explanation_label.grid(row=6, column=0, columnspan=2, sticky="w")

explanation_label3 = tk.Label(top, text="", bg="red", fg="white")
explanation_label3.grid(row=7, column=0, columnspan=2, sticky="w")

top.mainloop()

