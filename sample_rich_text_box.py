import tkinter as tk
from tkinter import font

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

def highlight_line():
    text.tag_remove("highlight", "1.0", tk.END)
    try:
        start = text.index("sel.first linestart")
        end = text.index("sel.last lineend +1c")
        text.tag_add("highlight", start, end)
    except tk.TclError:
        pass

def make_bold():
    try:
        text.tag_add("bold", "sel.first", "sel.last")
    except tk.TclError:
        pass

def make_italic():
    try:
        text.tag_add("italic", "sel.first", "sel.last")
    except tk.TclError:
        pass

def make_red():
    try:
        text.tag_add("red", "sel.first", "sel.last")
    except tk.TclError:
        pass

root = tk.Tk()
root.title("Rich Text Box Example")

# Fonts
bold_font = font.Font(weight="bold")
italic_font = font.Font(slant="italic")

# Text widget with scrollbars
frame = tk.Frame(root)
frame.pack(fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text = tk.Text(frame, wrap="word", undo=True, yscrollcommand=scrollbar.set)
text.pack(fill=tk.BOTH, expand=True)
scrollbar.config(command=text.yview)

# Tags for formatting
text.tag_configure("highlight", background="lightyellow")
text.tag_configure("bold", font=bold_font)
text.tag_configure("italic", font=italic_font)
text.tag_configure("red", foreground="red")

# Sample content
for i in range(1, 11):
    text.insert(tk.END, f"This is line {i}\n")

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(fill=tk.X)

tk.Button(button_frame, text="Copy", command=copy).pack(side=tk.LEFT)
tk.Button(button_frame, text="Cut", command=cut).pack(side=tk.LEFT)
tk.Button(button_frame, text="Paste", command=paste).pack(side=tk.LEFT)
tk.Button(button_frame, text="Highlight Line", command=highlight_line).pack(side=tk.LEFT)
tk.Button(button_frame, text="Bold", command=make_bold).pack(side=tk.LEFT)
tk.Button(button_frame, text="Italic", command=make_italic).pack(side=tk.LEFT)
tk.Button(button_frame, text="Red Text", command=make_red).pack(side=tk.LEFT)

# Keyboard shortcuts
text.bind("<Control-c>", copy)
text.bind("<Control-x>", cut)
text.bind("<Control-v>", paste)

root.mainloop()
