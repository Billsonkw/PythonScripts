import os
import sys
import fnmatch
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import subprocess

def browse_new():
    file_selected = filedialog.askopenfile(initialdir=lb_new_file.cget("text").strip())
    if file_selected:
        lb_new_file.config(text=file_selected.name.strip())
        
def browse_old():
    file_selected = filedialog.askopenfile(initialdir=lb_old_file.cget("text").strip())
    if file_selected:
        lb_old_file.config(text=file_selected.name.strip())      
        
def start_compare():
    # Validate Fields
    if not lb_new_file.cget("text").strip():
        messagebox.showinfo("Information", "A valid new file path and name is required")
        return
    new_file = lb_new_file.cget("text").strip()
    
    if not os.path.exists(new_file):
        messagebox.showinfo("Information", "A valid new file path and name is required")
        return

    if not lb_old_file.cget("text").strip():
        messagebox.showinfo("Information", "A valid old file path and name is required")
        return
    old_file = lb_old_file.cget("text").strip()
    
    if not os.path.exists(old_file):
        messagebox.showinfo("Information", "A valid old file path and name is required")
        return

    if lb_new_file.cget("text").strip() == lb_old_file.cget("text").strip():
        messagebox.showinfo("Information", "The new file and old file cannot be the same")
        return
    def trim_line_numbers(input_file, output_file, offset):
        try:
            with open(input_file, 'r') as f:
                contents = f.read()
        except FileNotFoundError:
            print(f"Error: The file '{input_file}' was not found.")
            return
        except Exception as e:
            print(f"An error occurred: {e} in file: {input_file}")
            return
        
        with open(output_file, "w") as ofile:
            for line in contents.splitlines():                
                if len(line) > offset:
                    ofile.write (f"{line[offset:]}\n")
                    
    trim_line_numbers(new_file, "C:/temp/capture/fc-new.txt", int(tb_offset_value.get().strip()))    
    trim_line_numbers(old_file, "C:/temp/capture/fc-old.txt", int(tb_offset_value.get().strip())) 
    with open("C:/Temp/RunCommand.bat", "w") as ofile:
        ofile.write(f"c:/windows/system32/fc.exe C:/Temp/Capture/fc-New.txt C:/Temp/Capture/fc-Old.txt >C:/Temp/CompareOut.txt/ \n")
        ofile.write("start c:/windows/system32/notepad.exe C:/Temp/Capture/fc-New.txt \n")    
        ofile.write("start c:/windows/system32/notepad.exe C:/Temp/Capture/fc-Old.txt \n") 
        ofile.write("start c:/windows/system32/notepad.exe C:/Temp/CompareOut.txt \n")      
    subprocess.Popen("C:/Temp/RunCommand.bat", shell=True)

# Create the main window
root = tk.Tk()
root.geometry("1034x134")  # Width x Height in pixels
root.title("Compare Two Files")

# Label for new file
lb_text = tk.Label(root, text="New File:")
lb_text.place(x=10, y=10)

# Container for New File
lb_new_file = tk.Label(root, text=" ", anchor='w', justify='left')
lb_new_file.place(x=80, y=10, width=930)

# Create Open Folder Browse for New File Button
btn_new_browse = tk.Button(root, text="...", command=browse_new)
btn_new_browse.place(x=940, y=10, width=50)

# Label for old file
lb_text = tk.Label(root, text="Old File:")
lb_text.place(x=10, y=40)

# Container for Old File
lb_old_file = tk.Label(root, text=" ", anchor='w', justify='left')
lb_old_file.place(x=80, y=40, width=930)

# Create Open Folder Browse for Old File Button
btn_old_browse = tk.Button(root, text="...", command=browse_old)
btn_old_browse.place(x=940, y=40, width=50)

# Label for Offset
lb_text = tk.Label(root, text="Line Offset:")
lb_text.place(x=10, y=70)

# Create Offset Value Entry Box
tb_offset_value = tk.Entry(root)
tb_offset_value.place(x=90, y=70, width=25)  # Add padding
tb_offset_value.insert(0, "5")

# Label for Minimum Offset
lb_text = tk.Label(root, text="Minimum Offset is 0:")
lb_text.place(x=125, y=70)

# Create Start Compare Button
btn_start_compare = tk.Button(root, text="Start", command=start_compare)
btn_start_compare.place(x=10, y=100, width=150)

# Run the application
root.mainloop()
