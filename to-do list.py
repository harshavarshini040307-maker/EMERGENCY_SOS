import tkinter as tk
from tkinter import messagebox

tasks=[]

def add_task():
    task=task_entry.get()
    if task!="":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0,tk.END)
    else:
        messagebox.showwarning("Select error","Please select a task to delete")

def update_listbox():
    listbox.delete(0,tk.END)
    for task in tasks:
        listbox.insert(tk.END,task)

root=tk.Tk()
root.title("To-Do List app")

task_entry=tk.Entry(root,width=40)
task_entry.pack(pady=10)

add_btn=tk.Button(root,text="Add Task",width=20,command=add_task)
add_btn.pack(pady=5)

listbox=tk.Listbox(root,width=50,height=10)
listbox.pack(pady=10)

root.mainloop()
        
