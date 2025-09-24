import os
import sys
import fnmatch
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import font
import subprocess
import argparse
import time
import re

def main():
    parser = argparse.ArgumentParser(description="Default File")
    parser.add_argument('--folder', type=str, default="C:/Temp/Default_File.txt", help="Folder to search in")
    args = parser.parse_args()
    default_file = args.folder.strip('"') # just in case the user enters backslashes with quotes
    if os.path.exists(default_file):
        with open(default_file, 'r') as f:
            contents = f.read()        
            for line in contents.splitlines():     
                default_file = line            
                break
    else:
        default_file = ""
    return default_file
        
def browse_file():
    file_selected = filedialog.askopenfile(initialdir=default_file)
    if file_selected:
        lb_file.config(text=file_selected.name.strip())
        with open("C:/Temp/Default_File.txt", "w") as ofile:   # Save the default file name            
            ofile.write (f"{file_selected.name.strip()}\n")

def clear_results():
    if var_clear.get() == 1:
        text.delete(0, tk.END)

def read_file():
    clear_results()
    file_selected = lb_file.cget("text").strip()
    if not os.path.exists(file_selected):
        messagebox.showinfo("Note", "Please select a file.")
        return
    try:
        with open(file_selected, 'r') as f:
            contents = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_selected}' was not found.")
        return
    except Exception as e:
        print(f"An error occurred: {e} in file: {file_selected}")
        return    
    for line in contents.splitlines():     
        text.insert(tk.END, line)
        
def read_hex():   
    clear_results()
    file_selected = lb_file.cget("text").strip()
    if not os.path.exists(file_selected):
        messagebox.showinfo("Note", "Please select a file.")
        return     
    with open("C:/temp/RunCommand.bat", "w") as ofile:               
        ofile.write (f"C:/Windows/System32/certutil.exe \"{file_selected}\" >C:/Temp/certutil.txt\n")
    subprocess.Popen("C:/Temp/RunCommand.bat", shell=True)
    #root.update()  # Processes pending events (similar to DoEvents)
    time.sleep(0.35)  # Pause to let the file system catch up.
    try:
        with open("C:/Temp/certutil.txt", 'r') as f:
            contents = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_selected}' was not found.")
        return
    except Exception as e:
        print(f"An error occurred: {e} in file: {file_selected}")
        return    
    for line in contents.splitlines():     
        text.insert(tk.END, line)
def find():     
    text.select_clear(0, tk.END)
    if not tb_find_value.get().strip():
        return # Clears the selection if the entry is empty
    found_ctr = 0
    ctr = 0
    search_value = tb_find_value.get().strip()
    for line in text.get(0, tk.END):
        match = search_value.lower() in line.lower() if var_case.get() == 1 else search_value in line
        if match:
            text.select_set(ctr)
            found_ctr += 1
        ctr += 1
    lb_found.config(text=f"{found_ctr} Found")
def replace():
    text.select_clear(0, tk.END)
    if not tb_find_value.get().strip():
        return # Clears the selection if the entry is empty    
    replace_ctr = 0
    ctr = 0
    search_value = tb_find_value.get().strip()
    search_length = len(search_value)
    replace_value = tb_replace_value.get().strip()
    for line in text.get(0, tk.END):
        if var_regex.get() == 1:
            # Use regex to find and replace
            pattern = re.compile(search_value, re.IGNORECASE if var_case.get() == 1 else 0)
            if pattern.search(line):
                fnd = pattern.search(line).group(0)
                text = text.get(ctr)
                text.delete(ctr)
                text.insert(ctr, text.replace(fnd, replace_value))
                text.select_set(ctr)
                replace_ctr += 1
                continue
        if var_case.get() == 1:
            lline = line.lower()
            index = lline.find(search_value.lower())
        else:
            index = line.find(search_value)
        if index != -1:
            fnd = line[index:index + search_length]
            text = text.get(ctr)
            text.delete(ctr)
            text.insert(ctr, text.replace(fnd, replace_value))
            text.select_set(ctr)
            replace_ctr += 1
        ctr += 1        
    lb_replaced.config(text=f"{replace_ctr} Replaced")

def trim_left():
    value = tb_trim_value.get().strip()
    if not value.isdigit():
        messagebox.showinfo("Note", "Please enter a valid number for trim amount.")
        return  
    nvalue = int(value)
    ctr = 0
    for line in text.get(0, tk.END):
        llen = len(line)
        if llen > nvalue:
            trimmed_line = line[nvalue:llen - nvalue]
            text.delete(ctr)
            text.insert(ctr, trimmed_line)
        ctr += 1
        
def pad_right():
    value = tb_trim_value.get().strip()
    if not value.isdigit():
        messagebox.showinfo("Note", "Please enter a valid number for trim amount.")
        return  
    nvalue = int(value)
    padded = " " * nvalue 
    ctr = 0
    for line in text.get(0, tk.END):
        padded_line = padded + line
        text.delete(ctr)
        text.insert(ctr, padded_line)
        ctr += 1
        
def copy(event=None):
    try:
        root.clipboard_clear()
        root.clipboard_append(text.get("sel.first", "sel.last"))
    except tk.TclError:
        pass  # No selection

def cut(event=None):
    try:
        copy()
        text.delete("sel.first", "sel.last")
    except tk.TclError:
        pass

def paste(event=None):
    try:
        text.insert(tk.INSERT, root.clipboard_get())
    except tk.TclError:
        pass

            
# Create the main window
root = tk.Tk()
root.geometry("800x600")  # Width x Height in pixels
root.title("EditText")

file_selected = ""
default_file = main()
contents = ""

frame = tk.Frame(root)
# Text widget with scrollbars
frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text = tk.Text(frame, wrap="word", undo=True, yscrollcommand=scrollbar.set)
text.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=text.yview)

# Keyboard shortcuts
text.bind("<Control-c>", copy)
text.bind("<Control-x>", cut)
text.bind("<Control-v>", paste)


#entry = tk.Entry(root, width=20, font=("Arial", 10))

# Create Open File Browser Button
btn_browse = tk.Button(root, text="Select File", command=browse_file)
btn_browse.place(x=10, y=10)

# Label File to Open
lb_file = tk.Label(root, text=default_file, anchor='w', justify='left', bg='lightgray')
lb_file.place(x=80, y=10, width=700)

# Create Read Text File Button
btn_browse = tk.Button(root, text="Read File", command=read_file)
btn_browse.place(x=10, y=40)

# Create Read File in Hex Format Button
btn_browse = tk.Button(root, text="Read in Hex", command=read_hex)
btn_browse.place(x=80, y=40)

# Create IntVar variables to hold the state of the checkboxes
var_clear = tk.IntVar(value=1)
var_regex = tk.IntVar(value=0)
var_case = tk.IntVar(value=1)

# Create Clear Results Before Read Check Box
cb_case = tk.Checkbutton(root, text="Clear Results Before Read", variable=var_clear)
cb_case.place(x=160, y=40)

# Create Find Entry Box
tb_find_value = tk.Entry(root)
tb_find_value.place(x=10, y=80, width=320)  # Add padding

# Create Find Button
btn_find = tk.Button(root, text="Find", command=find)
btn_find.place(x=350, y=80)

# Label for number of lines found
lb_found = tk.Label(root, anchor='w', justify='left')
lb_found.place(x=420, y=80, width=180)

# Create search checkboxes
cb_case = tk.Checkbutton(root, text="Ignore Case", variable=var_case)
cb_case.place(x=530, y=80)

# Create RegX Check Box
cb_case = tk.Checkbutton(root, text="RegEx", variable=var_regex)
cb_case.place(x=620, y=80)

# Create Replace Entry Box
tb_replace_value = tk.Entry(root)
tb_replace_value.place(x=10, y=120, width=320)  # Add padding

# Create Replace Button
btn_replace = tk.Button(root, text="Replace", command=replace)
btn_replace.place(x=350, y=120)

# Label for number of lines replaced
lb_replaced = tk.Label(root, anchor='w', justify='left')
lb_replaced.place(x=420, y=120, width=180)

# Create Trim Amount Entry Box
tb_trim_value = tk.Entry(root)
tb_trim_value.place(x=535, y=120, width=30)  # Add padding

# Create Trim Left Button
btn_trim_left = tk.Button(root, text="<", command=trim_left)
btn_trim_left.place(x=570, y=120)

# Create Trim Right Button
btn_trim_right = tk.Button(root, text=">", command=pad_right)
btn_trim_right.place(x=590, y=120)

# 

# Set a fixed-width font
fixed_font = ("Lucida Console", 10)  # or ("Courier New", 10)

# Run the application
root.mainloop()