import tkinter as tk
from tkinter import messagebox
expenses=[]
def add_expense():
    desc=desc_entry.get()
    if desc and amount:
        expenses.append((desc,float(amount)))

    messagebox.showinfo("Success","Expenses added")
    desc_entry.delete(0,tk.END)
    amount_entry.delete(0,tk.END)

def view_expenses():
    output.delete(1.0,tk.END)
    total=0
    for desc,amt in expenses:
        output.insert(tk.END,f"{desc}:${amt:.2f}\n")
        total+=amt
        output.insert(tk.END,f"\nTotal:${total:.2f}")
root=tk.Tk()
root.title("EXPENSE TRACKER")

tk.Label(root,text="Description").grid(row=0,column=0)
tk.Label(root,text="Amount").grid(row=1,column=0)

desc_entry=tk.Entry(root)
amount_entry=tk.Entry(root)
desc_entry.grid(row=0,column=1)
amount_entry.grid(row=1,column=1)

tk.Button(root,text="Add Expense",command=view_expenses).grid(row=4,column=0,columnspan=2)
tk.Button(root,text="view expense",command=view_expenses).grid(row=3,column=0,columnspan=2)

output=tk.Text(root,height=10,width=40)
output.grid(row=4,column=0,columnspan=2)

root.mainloop()

