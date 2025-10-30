import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("📝 To-Do List")
root.geometry("400x500")
root.config(bg="#f0f0f0")

tasks = []

# Functions
def add_task():
    task = entry_task.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
    else:
        listbox_tasks.insert(tk.END, task)
        entry_task.delete(0, tk.END)

def delete_task():
    try:
        selected_task = listbox_tasks.curselection()[0]
        listbox_tasks.delete(selected_task)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def clear_all():
    listbox_tasks.delete(0, tk.END)

def mark_done():
    try:
        index = listbox_tasks.curselection()[0]
        task = listbox_tasks.get(index)
        if not task.startswith("✅ "):
            listbox_tasks.delete(index)
            listbox_tasks.insert(tk.END, "✅ " + task)
    except:
        messagebox.showwarning("Warning", "Please select a task to mark done.")

# Title label
label_title = tk.Label(root, text="📝 My To-Do List", font=("Helvetica", 18, "bold"), bg="#f0f0f0", fg="#333")
label_title.pack(pady=10)

# Entry field
entry_task = tk.Entry(root, font=("Helvetica", 14))
entry_task.pack(pady=10, padx=20, fill=tk.X)

# Buttons frame
frame_buttons = tk.Frame(root, bg="#f0f0f0")
frame_buttons.pack(pady=5)

btn_add = tk.Button(frame_buttons, text="Add Task", width=10, command=add_task, bg="#4CAF50", fg="white")
btn_add.grid(row=0, column=0, padx=5)

btn_delete = tk.Button(frame_buttons, text="Delete Task", width=10, command=delete_task, bg="#f44336", fg="white")
btn_delete.grid(row=0, column=1, padx=5)

btn_done = tk.Button(frame_buttons, text="Mark Done", width=10, command=mark_done, bg="#2196F3", fg="white")
btn_done.grid(row=0, column=2, padx=5)

btn_clear = tk.Button(root, text="Clear All", width=12, command=clear_all, bg="#9C27B0", fg="white")
btn_clear.pack(pady=5)

# Listbox
listbox_tasks = tk.Listbox(root, font=("Helvetica", 14), height=15, selectbackground="#a6a6a6", bg="white", fg="#333")
listbox_tasks.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

# Start GUI loop
root.mainloop()