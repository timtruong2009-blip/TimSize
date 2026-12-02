import pathlib
import shutil
import customtkinter
from tkinter import messagebox

FILE_TYPES = {
    "Documents": [
        ".txt", ".doc", ".docx", ".odt", ".rtf",
        ".pdf", ".tex", ".pages", ".md", ".epub",
        ".mobi", ".djvu"
    ],

    "Spreadsheets": [
        ".xls", ".xlsx", ".xlsm", ".xlsb",
        ".csv", ".tsv", ".ods", ".numbers"
    ],

    "Presentations": [
        ".ppt", ".pptx", ".pps", ".odp", ".key"
    ],

    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp",
        ".tiff", ".webp", ".svg", ".ico", ".heic",
        ".raw", ".cr2", ".nef", ".arw", ".dng",
        ".avif", ".psd", ".ai", ".xcf", ".png~"
    ],

    "Videos": [
        ".mp4", ".avi", ".mkv", ".mov",
        ".wmv", ".flv", ".webm", ".mpeg",
        ".3gp", ".m4v", ".ts"
    ],

    "Audio": [
        ".mp3", ".wav", ".flac", ".aac",
        ".ogg", ".m4a", ".wma", ".aiff",
        ".opus", ".mid", ".midi"
    ],

    "Zip Folder": [
        ".zip", ".rar", ".7z", ".tar",
        ".gz", ".bz2", ".xz", ".cab"
    ],

    "Executables": [
        ".exe", ".msi", ".bat", ".cmd",
        ".com", ".apk", ".ipa", ".app",
        ".deb", ".rpm", ".pkg", ".appimage"
    ],

    "Programming": [
        ".py", ".pyw", ".pyc", ".ipynb",
        ".c", ".cpp", ".cc", ".h", ".hpp",
        ".java", ".class", ".jar", ".war",
        ".js", ".mjs", ".cjs", ".tsx",
        ".html", ".htm", ".css", ".scss",
        ".sass", ".less", ".php", ".asp",
        ".aspx", ".jsp", ".cs", ".go",
        ".rs", ".swift", ".kt", ".rb",
        ".pl", ".lua", ".r", ".sql",
        ".sh", ".ps1"
    ],

    "Databases": [
        ".db", ".sqlite", ".sqlite3",
        ".mdb", ".accdb", ".dbf"
    ],

    "Games": [
        ".sav", ".pak", ".asset",
        ".unitypackage", ".rom",
        ".nes", ".gba", ".wad"
    ],

    "Others": [

    ]
}


def start_the_organize():
    which_folder_to_organize = path_entry.get()
    starting_point = pathlib.Path(which_folder_to_organize)
    if not starting_point.exists() or not starting_point.is_dir():
        messagebox.showerror(
            "Invalid Folder",
            "The selected folder does not exist."
        )
        return

    folder_that_got_tick = {}
    for category, var in all_check_box.items():
        if var.get():
            folder_that_got_tick[category] = FILE_TYPES[category]

    for file in folder_that_got_tick:
        (starting_point / file).mkdir(exist_ok=True)

    move_list = []
    for file in starting_point.iterdir():
        if not file.is_file():
            continue
        if file.is_file():
            move_list.append(file)
    confirm = messagebox.askyesno(
        "Confirm Organization",
        f"Would move file: {move_list}\n\n"
        "Do you want to continue?"
    )
    if not confirm:
        return
    for file in starting_point.iterdir():
        if not file.is_file():
            continue
        if file.is_file():

            for name_of_file, types_of_file in folder_that_got_tick.items():
                if file.suffix.lower() in types_of_file:
                    shutil.move(file, starting_point / name_of_file)
                    break


window = customtkinter.CTk()
window.title("Smart File Organizer")
window.geometry("700x500")

path_label = customtkinter.CTkLabel(window, text="Which File")
path_label.grid(row=0, column=0, padx=10, pady=10)

path_entry = customtkinter.CTkEntry(window, placeholder_text="CTkEntry")
path_entry.insert(0, "D:/Downloads")
path_entry.grid(row=0, column=1, padx=10, pady=10)

all_check_box = {}

for index, item in enumerate(FILE_TYPES):
    row = index % 6  # 6 rows
    column = index // 6  # Then move to the next column

    check_var = customtkinter.BooleanVar(value=True)

    checkbox = customtkinter.CTkCheckBox(window,
                                         text=item,
                                         variable=check_var,
                                         width=220,
                                         height=20,
                                         checkbox_width=18,
                                         checkbox_height=18)
    checkbox.grid(
        row=row + 1,
        column=column,
        padx=20,
        pady=4,
        sticky="w"
    )
    all_check_box[item] = check_var

path_button = customtkinter.CTkButton(window, text="Start", command=start_the_organize)
path_button.grid(row=10,
                 column=0,
                 padx=20,
                 pady=4, )

window.mainloop()