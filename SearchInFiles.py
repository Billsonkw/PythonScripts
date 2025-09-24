import os
import sys
import fnmatch
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import subprocess
import argparse

def main():
    parser = argparse.ArgumentParser(description="Search Tool")
    parser.add_argument('--folder', type=str, default="C:/Temp/Capture/Devl/", help="Folder to search in")
    args = parser.parse_args()
    return args.folder.strip('"') # just in case the user enters backslashes with quotes

def browse_folder():
    folder_selected = filedialog.askdirectory(initialdir=lb_folder.cget("text").strip())
    if folder_selected:
        lb_folder.config(text=folder_selected)
        #root.update_idletasks()  # Update the window's geometry
        #root.geometry(f"{lb_folder.winfo_reqwidth() + 60}x{root.winfo_reqheight()}")  # Resize the window

def search():
    # Validate Fields
    if not tb_pattern.get().strip():
        messagebox.showinfo("Information", "A file pattern value is required")
        return
    if not tb_search_value.get().strip():
        messagebox.showinfo("Information", "A value to search is required")
        return

    lb_results.delete(0, tk.END)
    top_path = lb_folder.cget("text").strip()
    pattern = tb_pattern.get().strip()
    search_values = [val.strip() for val in tb_search_value.get().strip().split('|')]
    lb_results.insert(tk.END, f"Searching '{'|'.join(search_values)}' pattern '{pattern}' top '{top_path}'")

    def process_file(full_path):
        try:
            with open(full_path, 'r') as f:
                contents = f.read()
        except FileNotFoundError:
            print(f"Error: The file '{full_path}' was not found.")
            return
        except Exception as e:
            print(f"An error occurred: {e} in file: {full_path}")
            return

        results = []
        listname = False
        found_all = True  # Assume all values will be found

        for search_value in search_values:
            index = contents.lower().find(search_value.lower()) if var_case.get() == 1 else contents.find(search_value)
            if index == -1:
                found_all = False
                break  # No need to continue if one value is missing

            if not listname:
                results.append(f"{index} {full_path}")
                listname = True

            if var_finds.get() == 1:
                for line in contents.splitlines():
                    match = search_value.lower() in line.lower() if var_case.get() == 1 else search_value in line
                    if match:
                        results.append(line)

        if found_all:
            for val in results:
                lb_results.insert(tk.END, val)

    # Search files
    if var_subfolders.get() == 1:
        for top, _, files in os.walk(top_path):
            for file in files:
                if fnmatch.fnmatch(file, pattern):
                    process_file(os.path.normpath(os.path.join(top, file)))
    else:
        for file in os.listdir(top_path):
            if fnmatch.fnmatch(file, pattern):
                process_file(os.path.normpath(os.path.join(top_path, file)))

def edit_text():
    selected_indices = lb_results.curselection()
    if not selected_indices:
        messagebox.showinfo("Note", "No item selected.")
        return

    # Start from the first selected index
    i = selected_indices[0]
    v = i
    sr = lb_results.get(v)
    sv = tb_search_value.get().strip()
    while i >= 0:
        item = lb_results.get(i)
        
        # find and open the file if it exists
        if ":\\" in item:
            file_path = item.split(' ')[1]
            if os.path.exists(file_path):
                write_val = file_path
                if sv:
                    if v == i: 
                        write_val = f"{file_path}|{sv}\n"
                    else:
                        write_val = f"{file_path}|{sr}\n"
                    with open("C:/Temp/Default_File.txt", "w") as ofile:
                        ofile.write(f"{write_val}\n")
                subprocess.Popen("C:/Apps/PyScripts/dist/EditText.exe")
                break # Open the first found file and exit the loop
        i -= 1

def open_file():
    selected_indices = lb_results.curselection()
    if not selected_indices:
        messagebox.showinfo("Note", "No item selected.")
        return

    # Start from the first selected index
    i = selected_indices[0]
    while i >= 0:
        item = lb_results.get(i)
        
        # find and open the file if it exists
        if ":\\" in item:
            file_path = item.split(' ')[1]
            if os.path.exists(file_path):
                subprocess.Popen(["notepad.exe", file_path])
                break # Open the first found file and exit the loop
        i -= 1

    
# Create the main window
root = tk.Tk()
root.geometry("800x600")  # Width x Height in pixels
root.title("Search Within Files")

default_folder = main()

frame = tk.Frame(root)

#entry = tk.Entry(root, width=20, font=("Arial", 10))

# Label for File Pattern
lb_text = tk.Label(root, text="Pattern:")
lb_text.place(x=10, y=10)

# Create File Pattern Entry Box
tb_pattern = tk.Entry(root)
tb_pattern.insert(0, "*.tx*")
tb_pattern.place(x=75, y=10)

# Create Open Folder Browser Button
btn_browse = tk.Button(root, text="Select Folder", command=browse_folder)
btn_browse.place(x=225, y=10)

# Label Folder to Search
lb_folder = tk.Label(root, text=default_folder)
lb_folder.place(x=320, y=10)

# Create IntVar variables to hold the state of the checkboxes
var_case = tk.IntVar(value=1)
var_finds = tk.IntVar()
var_subfolders = tk.IntVar()
#var_same_row = tk.IntVar()

# Create search checkboxes
cb_case = tk.Checkbutton(root, text="Ignore Case", variable=var_case)
cb_case.place(x=10, y=40)

cb_finds = tk.Checkbutton(root, text="List Finds", variable=var_finds)
cb_finds.place(x=150, y=40)

cb_subfolders = tk.Checkbutton(root, text="Check SubFolders", variable=var_subfolders)
cb_subfolders.place(x=300, y=40)

# Same Row Checkbox
#cb_same_row = tk.Checkbutton(root, text="Check Pipe on Same Row", variable=var_same_row)
#cb_same_row.grid(row=20, column=3, padx=10, pady=5)

# Label Value to Search
lb_search_value = tk.Label(root, text="Value to Search:")
lb_search_value.place(x=10, y=70)

# Label Value to Search
lb_search_value = tk.Label(root, text="find|within find|")
lb_search_value.place(x=230, y=70)

# Create Search Value Entry Box
tb_search_value = tk.Entry(root)
tb_search_value.place(x=10, y=90, width=320)  # Add padding

# Create Search Button
btn_search = tk.Button(root, text="Search", command=search)
btn_search.place(x=350, y=90)

# Bind the Enter key to trigger the search button
root.bind('<Return>', lambda event: btn_search.invoke())

# Create Edit Text Button
btn_open = tk.Button(root, text="Edit Text", command=edit_text)
btn_open.place(x=570, y=90)

# Create Open File Button
btn_open = tk.Button(root, text="Open File", command=open_file)
btn_open.place(x=670, y=90)

# Set a fixed-width font
fixed_font = ("Lucida Console", 10)  # or ("Courier New", 10)

# Create Listbox
lb_results = tk.Listbox(root, selectmode=tk.ACTIVE, width=90, height=27, font=fixed_font)
lb_results.place(x=10, y=130)

# Create a vertical scrollbar
scrollbar = tk.Scrollbar(root, orient=tk.VERTICAL)

# Grid placement of Listbox and Scrollbar
scrollbar.place(x=750, y=130, height=440)

# Link scrollbar to listbox
lb_results.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=lb_results.yview)

# Run the application
root.mainloop()