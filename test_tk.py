import openpyxl
import pandas as pd
import shutil
import time
import tkinter as tk
from tkinter import messagebox

def submit():
    user_input = entry.get()
    messagebox.showinfo("Information", f"You entered: {user_input}")

# Create the main window
root = tk.Tk()
root.title("Simple Form")

# Create a label
label = tk.Label(root, text="Enter something:")
label.pack(pady=10)

# Create an entry field
entry = tk.Entry(root)
entry.pack(pady=10)

# Create a submit button
submit_button = tk.Button(root, text="Submit", command=submit)
submit_button.pack(pady=10)

# Run the application
root.mainloop()
