import tkinter as tk
from tkinter import ttk
from constants import *
from calculate_finances import calculate_finances, apply_updates, apply_savings_updates


# =========================
# WINDOW SETUP
# =========================

window = tk.Tk()
window.title("Finance Tracker")
window.geometry("900x1100")  # Sets starting window size
window.configure(bg="#1e1e1e")  # Dark background for entire app


# =========================
# STYLE SYSTEM (DARK MODE)
# =========================

style = ttk.Style()
style.theme_use("clam")  
# 'clam' is best base theme for custom colors

# --- Color Palette ---
DARK_BG = "#1e1e1e"        # Main window background
CARD_BG = "#2a2a2a"        # Card / frame background
ACCENT = "#3a86ff"         # Button / highlight color
TEXT_COLOR = "#f1f1f1"     # Main text color
SUBTLE_TEXT = "#aaaaaa"    # Muted secondary text
GREEN = "#4caf50"          # Positive money color
RED = "#ff4d4d"            # Negative money color

# --- Global Label Styling ---
style.configure(
    "TLabel",
    background=CARD_BG,     # Makes labels blend with card
    foreground=TEXT_COLOR,
    font=("Helvetica", 11)
)

# --- Section Header Style ---
style.configure(
    "Header.TLabel",
    background=CARD_BG,
    foreground=TEXT_COLOR,
    font=("Helvetica", 14, "bold")
)

# --- Frame Styling (Cards) ---
style.configure(
    "TLabelframe",
    background=DARK_BG,     # Outer area stays dark
    foreground=TEXT_COLOR
)

style.configure(
    "TLabelframe.Label",
    background=DARK_BG,
    foreground=TEXT_COLOR,
    font=("Helvetica", 13, "bold")
)

# --- Button Styling ---
style.configure(
    "TButton",
    background=ACCENT,
    foreground="white",
    font=("Helvetica", 11),
    padding=6
)

style.map(
    "TButton",
    background=[("active", "#2f6edc")]  # Darker blue on hover
)


# =========================
# GRID CONFIGURATION
# =========================

# Makes all 3 columns expand evenly
for col in range(3):
    window.columnconfigure(col, weight=1)


# =========================
# STORAGE DICTIONARIES
# =========================

bills_labels = {}
allocation_labels = {}
savings_labels = {}

def format_name(name):
    return name.replace("_", " ").title()


# =========================
# TOP INPUT SECTION
# =========================

check_label = ttk.Label(window, text="Current Check:", style="Header.TLabel")
check_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")

check_entry = ttk.Entry(window)
check_entry.grid(row=0, column=1, padx=20, pady=20, sticky="ew")

calculate_button = ttk.Button(window, text="Calculate", style="TButton")
calculate_button.grid(row=0, column=2, padx=20, pady=20)


# =========================
# SUMMARY FRAME (CARD)
# =========================

summary_frame = ttk.LabelFrame(window, text="Summary")
summary_frame.grid(row=1, column=0, columnspan=3, padx=20, pady=15, sticky="ew")

summary_frame.columnconfigure(0, weight=1)

result_label = ttk.Label(
    summary_frame,
    text="Remaining after Bills and Long Term Investing:",
    style="Header.TLabel"
)
result_label.grid(row=0, column=0, padx=15, pady=15)


# =========================
# BILLS FRAME (CARD)
# =========================

bills_frame = ttk.LabelFrame(window, text="Bills")
bills_frame.grid(row=2, column=0, columnspan=3, padx=20, pady=15, sticky="ew")

bills_frame.columnconfigure(0, weight=3)
bills_frame.columnconfigure(1, weight=1)


# =========================
# ALLOCATION FRAME (CARD)
# =========================

allocation_frame = ttk.LabelFrame(window, text="Remaining Allocation")
allocation_frame.grid(row=3, column=0, columnspan=3, padx=20, pady=15, sticky="ew")

allocation_frame.columnconfigure(0, weight=3)
allocation_frame.columnconfigure(1, weight=1)
allocation_frame.columnconfigure(2, weight=1)


# =========================
# CALCULATION LOGIC
# =========================

def on_calculate():
    check_value = check_entry.get()
    current_check = float(check_value)

    results = calculate_finances(current_check, stored_totals)
    remaining = results["summary"]["remaining"]
    apply_updates(results)

    savings_data = results["non-invested_savings_totals"]

    # ------------------------
    # BILLS DISPLAY
    # ------------------------

    for index, (bill, total) in enumerate(results["bills"].items()):
        if bill not in bills_labels:
            name_label = ttk.Label(bills_frame)
            amount_label = ttk.Label(bills_frame)

            name_label.grid(row=index, column=0, sticky="w", padx=15, pady=6)
            amount_label.grid(row=index, column=1, sticky="e", padx=15, pady=6)

            bills_labels[bill] = (name_label, amount_label)

        name_label, amount_label = bills_labels[bill]
        name_label.config(text=format_name(bill))
        amount_label.config(text=f"${total:.2f}")

    # ------------------------
    # ALLOCATION DISPLAY
    # ------------------------

    for index, (key, value) in enumerate(results["allocation"].items()):
        if key not in allocation_labels:
            name_label = ttk.Label(allocation_frame)
            amount_label = ttk.Label(allocation_frame)

            name_label.grid(row=index, column=0, sticky="w", padx=15, pady=6)
            amount_label.grid(row=index, column=1, sticky="e", padx=15, pady=6)

            allocation_labels[key] = (name_label, amount_label)

        name_label, amount_label = allocation_labels[key]
        name_label.config(text=format_name(key))

        if "added" in key:
            amount_label.config(text=f"+${value:.2f}", foreground=SUBTLE_TEXT)
        else:
            amount_label.config(text=f"${value:.2f}")

    # ------------------------
    # SAVINGS TOTAL DISPLAY
    # ------------------------

    start_row = len(allocation_labels)

    for i, (key, data) in enumerate(savings_data.items()):
        row_index = start_row + i

        if key not in savings_labels:
            name_label = ttk.Label(allocation_frame)
            added_label = ttk.Label(allocation_frame)
            total_label = ttk.Label(allocation_frame)

            name_label.grid(row=row_index, column=0, sticky="w", padx=15, pady=6)
            added_label.grid(row=row_index, column=1, sticky="e", padx=15, pady=6)
            total_label.grid(row=row_index, column=2, sticky="e", padx=15, pady=6)

            savings_labels[key] = (name_label, added_label, total_label)

        name_label, added_label, total_label = savings_labels[key]

        name_label.config(text=format_name(key))
        added_label.config(text=f"+${data['added']:.2f}", foreground=SUBTLE_TEXT)
        total_label.config(
            text=f"${data['total']:.2f}",
            font=("Helvetica", 11, "bold")
        )

    apply_savings_updates(savings_data)

    # ------------------------
    # SUMMARY COLOR LOGIC
    # ------------------------

    result_label.config(
        text=f"Remaining: ${remaining:.2f}",
        foreground=GREEN if remaining >= 0 else RED
    )


calculate_button.config(command=on_calculate)

window.mainloop()