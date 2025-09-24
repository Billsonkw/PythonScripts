import tkinter as tk

def show_selection():
    selected_options = []
    if var1.get():
        selected_options.append("Option 1")
    if var2.get():
        selected_options.append("Option 2")
    if var3.get():
        selected_options.append("Option 3")
    message = "You selected: " + ", ".join(selected_options)
    label.config(text=message)

# Create the main window
root = tk.Tk()
root.title("Checkbox Example")

# Create IntVar variables to hold the state of the checkboxes
var1 = tk.IntVar()
var2 = tk.IntVar()
var3 = tk.IntVar()

# Create checkboxes
checkbox1 = tk.Checkbutton(root, text="Option 1", variable=var1)
checkbox1.grid(row=0, column=0, padx=10, pady=5)

checkbox2 = tk.Checkbutton(root, text="Option 2", variable=var2)
checkbox2.grid(row=1, column=0, padx=10, pady=5)

checkbox3 = tk.Checkbutton(root, text="Option 3", variable=var3)
checkbox3.grid(row=2, column=0, padx=10, pady=5)

# Create a button to show the selected options
button = tk.Button(root, text="Show Selection", command=show_selection)
button.grid(row=3, column=0, padx=10, pady=10)

# Create a label to display the selected options
label = tk.Label(root, text="You selected: ")
label.grid(row=4, column=0, padx=10, pady=10)

# Run the application
root.mainloop()
