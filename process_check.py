import tkinter as tk
from tkinter import ttk
from constants import *
from variable_saves import load_variable, save_variable

def process_check(entry):
    try:
        current_check = float(entry.get())
        print(current_check)
        entry.delete(0, tk.END)
    except ValueError:
        print("Invalid Number")