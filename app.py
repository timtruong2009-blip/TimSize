import os
import pathlib
import shutil
import customtkinter
from tkinter import messagebox
from tkinter import ttk


def scan_folder(path):
    with os.scandir(path) as file:
        return list(file)

def scan_all(start_path):
    to_check = [start_path]      # folders waiting to be checked
    file_count = 0
    total_size = 0

    while to_check:                      # keep going until no folders are left
        folder = to_check.pop()          # take one folder off the list
        try:
            with os.scandir(folder) as entries:
                for item in entries:
                    if item.is_symlink():
                        continue
                    if item.is_dir():
                        to_check.append(item.path)   # check this one later
                    elif item.is_file():
                        file_count += 1
                        total_size += item.stat().st_size
        except OSError:
            pass                         # can't open this folder, skip it

    return file_count, total_size

print(scan_all("C:/"))

window = customtkinter.CTk()
window.title("Tim File Scanner")

window_height = 500
window_width = 900

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x_coordinate = int((screen_width/2) - (window_width/2))
y_coordinate = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

tree = ttk.Treeview(window, columns=("size",))
tree.heading("#0", text="Name")
tree.heading("size", text="Size")
tree.pack(fill="both", expand=True, padx=10, pady=10)


start = scan_folder("C:/")

for item in start:
    print(item)
    new_folder = tree.insert("", "end", text= item.name, values=(item.stat().st_size,))

# tree = ttk.Treeview(window, columns=("size",))
# tree.heading("#0", text="Name")
# tree.heading("size", text="Size")
# tree.pack(fill="both", expand=True, padx=10, pady=10)
#
# folder = tree.insert("", "end", text="Downloads", values=("3.5 GB",))
# tree.insert(folder, "end", text="video.mp4", values=("3.0 GB",))
# tree.insert(folder, "end", text="notes.txt", values=("2 KB",))

window.mainloop()