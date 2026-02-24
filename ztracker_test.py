import tkinter as tk
from tkinter import ttk
from constants import *
from variable_saves import load_variable, save_variable

def process_check():
    try:
        current_check = float(check_entry.get())

        after_bills = current_check - total_bills
        after_bills = round(after_bills, 2)

        long_term_left = round(after_bills - roth_ira - hsa, 2)

        # Update Labels Instead of Print
        after_bills_label.config(
            text=f"Left after bills: ${after_bills}"
        )

        after_invest_label.config(
            text=f"Left after bills & investments: ${long_term_left}"
        )

        if long_term_left > 0:
            guilt_free = round(long_term_left * guilt_free_percent, 2)
            guilt_free_label.config(
                text=f"Guilt Free Spending: ${guilt_free}"
            )

        check_entry.delete(0, tk.END)

    except ValueError:
        after_bills_label.config(text="Please enter a valid number")

def main():
    global check_entry
    global after_bills_label
    global after_invest_label
    global guilt_free_label

    window = tk.Tk()
    window.title("Finance Tracker")
    window.geometry("500x400")

    ttk.Label(window, text="Current Check:").pack(pady=10)

    check_entry = ttk.Entry(window, width=20)
    check_entry.pack()

    ttk.Button(window, text="Submit", command=process_check).pack(pady=10)

    # OUTPUT LABELS
    after_bills_label = ttk.Label(window, text="")
    after_bills_label.pack(pady=5)

    after_invest_label = ttk.Label(window, text="")
    after_invest_label.pack(pady=5)

    guilt_free_label = ttk.Label(window, text="")
    guilt_free_label.pack(pady=5)

    window.mainloop()

if __name__ == "__main__":
    main()