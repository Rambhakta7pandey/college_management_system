import tkinter as tk
from tkinter import filedialog, messagebox
import requests

def download_file():
    # URL to your file on the local server
    file_url = 'https://app.readthedocs.org/projects/djangoapibook/downloads/pdf/latest/'

    # Prompt user for save location
    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        title="Save File As"
    )

    if not save_path:
        return  # User cancelled

    try:
        # Fetch file from local server
        response = requests.get(file_url)
        response.raise_for_status()  # Raise error for bad status

        # Write the file to the chosen location
        with open(save_path, 'wb') as f:
            f.write(response.content)

        messagebox.showinfo("Success", "File downloaded successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to download file:\n{e}")

# Tkinter UI setup
root = tk.Tk()
root.title("File Downloader")

download_btn = tk.Button(root, text="Download File", command=download_file)
download_btn.pack(pady=20)

root.mainloop()
