import tkinter as tk
from tkinter import ttk
import subprocess, os, csv

def load_index():
    """Read index.csv and show file name & path in GUI"""
    for i in t.get_children():
        t.delete(i)

    if os.path.exists("index.csv"):
        with open("index.csv", newline="") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    path = row[0]
                    t.insert("", "end", values=(os.path.basename(path), path))

def s():
    r = subprocess.run(["./search", e.get()], capture_output=True, text=True)
    for i in t.get_children():
        t.delete(i)

    if r.stdout:
        _, fs = r.stdout.split(",", 1)
        for f in fs.split("|"):
            if f:
                t.insert("", "end", values=(os.path.basename(f), f))

root = tk.Tk()
root.geometry("800x500")

tk.Label(root, text="Smart File Search", font=("Segoe UI", 16, "bold")).pack()

e = tk.Entry(root, width=40)
e.pack()

tk.Button(root, text="Search", command=s).pack()

t = ttk.Treeview(root, columns=("File", "Path"), show="headings")
t.heading("File", text="File")
t.heading("Path", text="Path")
t.pack(fill=tk.BOTH, expand=True)

# 🔹 Load index.csv on startup
load_index()

root.mainloop()
