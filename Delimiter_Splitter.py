import tkinter as tk
from tkinter import ttk

def split_to_rows():
    """
    Reads the delimiter and the row-of-values from the two Entry widgets,
    splits the text on that delimiter, and populates the Listbox with each piece.
    """
    delim = delimiter_entry.get()
    text = values_entry.get()

    # Clear previous results
    output_listbox.delete(0, tk.END)

    if not delim:
        output_listbox.insert(tk.END, "Please enter a delimiter.")
        return

    # Split and strip whitespace
    pieces = [piece.strip() for piece in text.split(delim)]

    # If the row was empty or nothing splits
    if len(pieces) == 1 and pieces[0] == "":
        output_listbox.insert(tk.END, "(No values to split)")
        return

    # Insert each piece into the Listbox
    for piece in pieces:
        output_listbox.insert(tk.END, piece)

def copy_results():
    """
    Copies all items in the Listbox to the clipboard, joined by newline.
    """
    items = output_listbox.get(0, tk.END)
    if not items:
        return  # Nothing to copy
    joined = "\n".join(items)
    # Clear the clipboard and append joined text
    root.clipboard_clear()
    root.clipboard_append(joined)

def clear_all():
    """
    Clears the delimiter Entry, values Entry, and the Listbox output.
    """
    delimiter_entry.delete(0, tk.END)
    values_entry.delete(0, tk.END)
    output_listbox.delete(0, tk.END)

# --- Main tkinter setup ---

root = tk.Tk()
root.title("Delimiter_Splitter")
root.resizable(False, False)
root.geometry("500x380")  # Increased height to fit new buttons

# ------ Row 0: Delimiter Label + Entry ------

delimiter_label = ttk.Label(root, text="Delimiter symbol:")
delimiter_label.grid(row=0, column=0, padx=(20, 5), pady=(20, 5), sticky="w")

delimiter_entry = ttk.Entry(root, width=5)
delimiter_entry.grid(row=0, column=1, padx=(0, 20), pady=(20, 5), sticky="w")

# ------ Row 1: Values Label + Entry ------

values_label = ttk.Label(root, text="Enter values (all on one line):")
values_label.grid(row=1, column=0, padx=(20, 5), pady=(5, 5), sticky="w")

values_entry = ttk.Entry(root, width=50)  # 50 chars wide
values_entry.grid(row=1, column=1, columnspan=2, padx=(0, 20), pady=(5, 5), sticky="we")

# Make column 1 expandable so the Values Entry can stretch
root.grid_columnconfigure(1, weight=1)

# ------ Row 2: Buttons (Split, Copy, Clear) ------

split_button = ttk.Button(root, text="Split", command=split_to_rows)
split_button.grid(row=2, column=0, padx=(20, 5), pady=(10, 5), sticky="we")

copy_button = ttk.Button(root, text="Copy Results", command=copy_results)
copy_button.grid(row=2, column=1, padx=5, pady=(10, 5), sticky="we")

clear_button = ttk.Button(root, text="Clear All", command=clear_all)
clear_button.grid(row=2, column=2, padx=(5, 20), pady=(10, 5), sticky="we")

# ------ Row 3: Output Listbox with Scrollbar ------

output_frame = ttk.Frame(root)
output_frame.grid(row=3, column=0, columnspan=3, padx=20, pady=(5, 20), sticky="nsew")

# Make row 3 expand vertically if window is resized
root.grid_rowconfigure(3, weight=1)

output_scrollbar = ttk.Scrollbar(output_frame, orient=tk.VERTICAL)
output_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

output_listbox = tk.Listbox(
    output_frame,
    yscrollcommand=output_scrollbar.set,
    height=12,
    width=60
)
output_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
output_scrollbar.config(command=output_listbox.yview)

# Start the main loop
root.mainloop()
