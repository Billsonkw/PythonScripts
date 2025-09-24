import os
import sys
import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import argparse
import time
import re

def main():
    with open("C:/Temp/Default_File.txt", 'r') as f:
        row1 = f.readline().strip()
        read_arr=row1.split('|')
        file_path = read_arr[0]
        with open(file_path, 'r') as f:
            contents = f.read() 
        lb_results.insert(tk.END, contents)
        tb_find_value.insert(0, read_arr[1])
        lb_file.config(text=file_path)

def browse_file():
    file_selected = filedialog.askopenfile(initialdir=default_file)
    if file_selected:
        lb_file.config(text=file_selected.name.strip())
        with open("C:/Temp/Default_File.txt", "w") as ofile:
            ofile.write(f"{file_selected.name.strip()}\n")

def clear_results():
    if var_clear.get() == 1:
        lb_results.delete("1.0", tk.END)

def read_file():
    clear_results()
    file_selected = lb_file.cget("text").strip()
    if not os.path.exists(file_selected):
        messagebox.showinfo("Note", "Please select a file.")
        return
    try:
        with open(file_selected, 'r') as f:
            contents = f.read()
        lb_results.insert(tk.END, contents)
    except Exception as e:
        print(f"An error occurred: {e}")

def read_hex():
    clear_results()
    file_selected = lb_file.cget("text").strip()
    if not os.path.exists(file_selected):
        messagebox.showinfo("Note", "Please select a file.")
        return
    with open("C:/temp/RunCommand.bat", "w") as ofile:
        ofile.write(f"C:/Windows/System32/certutil.exe \"{file_selected}\" >C:/Temp/certutil.txt\n")
    subprocess.Popen("C:/Temp/RunCommand.bat", shell=True)
    time.sleep(0.35)
    try:
        with open("C:/Temp/certutil.txt", 'r') as f:
            contents = f.read()
        lb_results.insert(tk.END, contents)
    except Exception as e:
        print(f"An error occurred: {e}")

def find():
    lb_results.tag_remove("highlight", "1.0", tk.END)
    lb_found.config(text="")
    lb_replaced.config(text="")
    search_value = tb_find_value.get().strip()
    if not search_value:
        return
    content = lb_results.get("1.0", tk.END)
    found_ctr = 0
    flags = re.IGNORECASE if var_case.get() == 1 else 0
    try:
        pattern = re.compile(search_value if var_regex.get() else re.escape(search_value), flags)
        for match in pattern.finditer(content):
            start_idx = f"1.0 + {match.start()} chars"
            end_idx = f"1.0 + {match.end()} chars"
            lb_results.tag_add("highlight", start_idx, end_idx)
            found_ctr += 1
        lb_results.tag_config("highlight", background="yellow")
        lb_found.config(text=f"{found_ctr} Found")
    except re.error:
        messagebox.showinfo("Note", "Invalid regular expression.")

def replace():
    lb_results.tag_remove("highlight", "1.0", tk.END)
    lb_found.config(text="")
    lb_replaced.config(text="")
    search_value = tb_find_value.get().strip()
    replace_value = tb_replace_value.get().strip()
    if not search_value:
        return
    content = lb_results.get("1.0", tk.END)
    flags = re.IGNORECASE if var_case.get() == 1 else 0
    try:
        pattern = re.compile(search_value if var_regex.get() else re.escape(search_value), flags)
        new_content, replace_ctr = pattern.subn(replace_value, content)
        lb_results.delete("1.0", tk.END)
        lb_results.insert("1.0", new_content)
        lb_replaced.config(text=f"{replace_ctr} Replaced")
    except re.error:
        messagebox.showinfo("Note", "Invalid regular expression.")

def trim_left():
    value = tb_trim_value.get().strip()
    if not value.isdigit():
        messagebox.showinfo("Note", "Please enter a valid number for trim amount.")
        return
    nvalue = int(value)
    lines = lb_results.get("1.0", tk.END).splitlines()
    trimmed = [line[nvalue:] if len(line) > nvalue else "" for line in lines]
    lb_results.delete("1.0", tk.END)
    lb_results.insert("1.0", "\n".join(trimmed))

def pad_right():
    value = tb_trim_value.get().strip()
    if not value.isdigit():
        messagebox.showinfo("Note", "Please enter a valid number for trim amount.")
        return
    nvalue = int(value)
    padding = " " * nvalue
    lines = lb_results.get("1.0", tk.END).splitlines()
    padded = [padding + line for line in lines]
    lb_results.delete("1.0", tk.END)
    lb_results.insert("1.0", "\n".join(padded))
    
def on_alt_button_press(event):
    global block_start
    if event.state & 0x0008:  # Alt key
        block_start = lb_results.index(f"@{event.x},{event.y}")
        lb_results.tag_remove("block", "1.0", tk.END)

def on_alt_drag(event):
    global block_start, block_end
    if block_start and (event.state & 0x0008):  # Alt key
        block_end = lb_results.index(f"@{event.x},{event.y}")
        highlight_block(block_start, block_end)

def highlight_block(start, end):
    lb_results.tag_remove("block", "1.0", tk.END)
    start_line, start_col = map(int, start.split('.'))
    end_line, end_col = map(int, end.split('.'))

    if start_line > end_line or (start_line == end_line and start_col > end_col):
        start_line, end_line = end_line, start_line
        start_col, end_col = end_col, start_col

    for line in range(start_line, end_line + 1):
        s_idx = f"{line}.{start_col}"
        e_idx = f"{line}.{end_col}"
        lb_results.tag_add("block", s_idx, e_idx)

    lb_results.tag_config("block", background="lightblue")

def copy_block(event=None):
    if not lb_results.tag_ranges("block"):
        return
    ranges = lb_results.tag_ranges("block")
    lines = []
    for i in range(0, len(ranges), 2):
        start = ranges[i]
        end = ranges[i+1]
        text = lb_results.get(start, end)
        lines.append(text)
    block_text = "\n".join(lines)
    root.clipboard_clear()
    root.clipboard_append(block_text)
    return "break"

def remove_dash():
    try:
        clipboard_content = root.clipboard_get()
        new_content = clipboard_content.replace("-", "")
        root.clipboard_clear()
        root.clipboard_append(new_content)
    except tk.TclError:
        print("Clipboard is empty or contains non-text data.")

def save_as():
    file_selected = filedialog.asksaveasfile(mode="w", defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_selected:
        lb_file.config(text=file_selected.name.strip())
        content = lb_results.get("1.0", tk.END)  # Get all text from the Text widget
        file_selected.write(content)
        file_selected.close()

# GUI Setup
root = tk.Tk()
root.geometry("800x620")
root.title("EditText")

var_clear = tk.IntVar(value=1)
var_regex = tk.IntVar(value=0)
var_case = tk.IntVar(value=1)

file_selected = ""
contents = ""
default_file = "C:/Temp/Default_File.txt"

# Variables for block selection
block_start = None
block_end = None

fixed_font = ("Lucida Console", 10)

btn_browse = tk.Button(root, text="Select File", command=browse_file)
btn_browse.place(x=10, y=10)

lb_file = tk.Label(root, text=default_file, anchor='w', justify='left', bg='lightgray')
lb_file.place(x=80, y=10, width=700)

tk.Button(root, text="Read File", command=read_file).place(x=10, y=40)
tk.Button(root, text="Read in Hex", command=read_hex).place(x=80, y=40)

tk.Checkbutton(root, text="Clear Results Before Read", variable=var_clear).place(x=160, y=40)

btn_dash = tk.Button(root, text="-", command=remove_dash)
btn_dash.place(x=620, y=40)

tb_find_value = tk.Entry(root)
tb_find_value.place(x=10, y=80, width=320)

tk.Button(root, text="Find", command=find).place(x=350, y=80)
lb_found = tk.Label(root, anchor='w', justify='left')
lb_found.place(x=420, y=80, width=180)

tk.Checkbutton(root, text="Ignore Case", variable=var_case).place(x=530, y=80)
tk.Checkbutton(root, text="RegEx", variable=var_regex).place(x=620, y=80)

tb_replace_value = tk.Entry(root)
tb_replace_value.place(x=10, y=120, width=320)

tk.Button(root, text="Replace", command=replace).place(x=350, y=120)
lb_replaced = tk.Label(root, anchor='w', justify='left')
lb_replaced.place(x=420, y=120, width=180)

tb_trim_value = tk.Entry(root)
tb_trim_value.place(x=535, y=120, width=30)

tk.Button(root, text="<", command=trim_left).place(x=570, y=120)
tk.Button(root, text=">", command=pad_right).place(x=590, y=120)
tk.Button(root, text="Save As", command=save_as).place(x=650, y=120)

# Text widget with horizontal and vertical scrollbars
lb_results = tk.Text(root, wrap="none", font=fixed_font)
lb_results.place(x=10, y=150, width=740, height=440)

scrollbar_y = tk.Scrollbar(root, orient=tk.VERTICAL, command=lb_results.yview)
scrollbar_y.place(x=750, y=150, height=440)
lb_results.config(yscrollcommand=scrollbar_y.set)

scrollbar_x = tk.Scrollbar(root, orient=tk.HORIZONTAL, command=lb_results.xview)
scrollbar_x.place(x=10, y=590, width=740)
lb_results.config(xscrollcommand=scrollbar_x.set)

lb_results.bind("<Alt-Button-1>", on_alt_button_press)
lb_results.bind("<Alt-B1-Motion>", on_alt_drag)
lb_results.bind("<Control-c>", copy_block)

main()

root.mainloop()