import tkinter as tk
from tkinter import ttk
from constants import *
from variable_saves import load_variable, save_variable
from process_check import process_check
from calculate_finances import calculate_finances, apply_updates

window = tk.Tk()
window.title("Finance Tracker")

window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.columnconfigure(2, weight=1)

bills_labels = {}
allocation_labels = {}

def format_name(name):
    return name.replace("_", " ").title()

check_label = tk.Label(window, text="Current Check:")
check_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

check_entry = tk.Entry(window)
check_entry.grid(row=0, column=1, padx=10, pady=5)

def on_calculate():
    check_value = check_entry.get()
    current_check = float(check_value)

    results = calculate_finances(current_check, stored_totals)
    remaining = results["summary"]["remaining"]
    apply_updates(results)

    # This creates labels if they don't exist
    for index, (bill, total) in enumerate(results["bills"].items()):
        if bill not in bills_labels:
            name_label = tk.Label(bills_frame)
            amount_label = tk.Label(bills_frame)

            name_label.grid(row=index, column=0, sticky="w", padx=5)
            amount_label.grid(row=index, column=1, sticky="e", padx=5)

            bills_labels[bill] = (name_label, amount_label)

    # Updates Labels every time Calculate Button is clicked
    for bill, total in results["bills"].items():
        name_label, amount_label = bills_labels[bill]
        name_label.config(text=format_name(bill))
        amount_label.config(text=f"${total:.2f}")

    for index, (key, value) in enumerate(results["allocation"].items()):
        if key not in allocation_labels:
            name_label = tk.Label(allocation_frame)
            amount_label = tk.Label(allocation_frame)

            name_label.grid(row=index, column=0, sticky="w", padx=5)
            amount_label.grid(row=index, column=1, sticky="e", padx=5)

            allocation_labels[key] = (name_label, amount_label)

    for key, value in results["allocation"].items():
        name_label, amount_label = allocation_labels[key]
        
        display_name = format_name(key)

        if "added" in key:
            amount_label.config(text=f"+${value:.2f}")
        else:
            amount_label.config(text=f"${value:.2f}")

        name_label.config(text=display_name)

    # Config updates the label created later so it doesn't have to get remade
    result_label.config(text=f"Remaining: ${remaining:.2f}")

calculate_button = tk.Button(window, text="Calculate", command=on_calculate)
calculate_button.grid(row=0, column=2, padx=10, pady=5)

summary_frame = tk.LabelFrame(window, text="Summary")
summary_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

result_label = tk.Label(summary_frame, text="Remaining after Bills and Long Term Investing: ")
result_label.grid(row=0, column=0, columnspan=3, padx=5, pady=5)

bills_frame = tk.LabelFrame(window, text="Bills")
bills_frame.grid(row=3, column=0, columnspan=3, padx=10, pady=10, sticky="ew")

allocation_frame = tk.LabelFrame(window, text="Remaining Allocation")
allocation_frame.grid(row=4, column=0, columnspan=3, padx=10, pady=10, sticky="ew")



window.mainloop()
