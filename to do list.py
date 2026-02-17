import tkinter as tk

root = tk.Tk()
root.title("My To-Do List")
root.geometry("400x400")

task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

task_listbox = tk.Listbox(root, width=40, height=10)
task_listbox.pack(pady=10)

def add_task():
    task = task_entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)

def delete_task():
    selected_task = task_listbox.curselection()
    if selected_task:
        task_listbox.delete(selected_task)

def clear_tasks():
    task_listbox.delete(0, tk.END)

tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)
tk.Button(root, text="Clear All", command=clear_tasks).pack(pady=5)

root.mainloop()
