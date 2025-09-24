import tkinter as tk
from tkinter import messagebox

def submit():
    selected_items = list_box.curselection()
    selected_texts = [list_box.get(i) for i in selected_items]
    messagebox.showinfo("Information", f"You selected: {', '.join(selected_texts)}")

# Create the main window
root = tk.Tk()
root.title("List Box Example")

# Create a label
label = tk.Label(root, text="Select items from the list:")
label.pack(pady=10)

# Create a list box
list_box = tk.Listbox(root, selectmode=tk.MULTIPLE)
items = ["Item 1", "Item 2", "Item 3", "Item 4", "Item 5"]
for item in items:
    list_box.insert(tk.END, item)
list_box.pack(pady=10)

# Create a submit button
submit_button = tk.Button(root, text="Submit", command=submit)
submit_button.pack(pady=10)

# Run the application
root.mainloop()
