import tkinter as tk
from tkinter import messagebox

# Store expenses
expenses = []

# Add expense
def add_expense():
    name = name_entry.get()
    amount = amount_entry.get()

    if name == "" or amount == "":
        messagebox.showwarning("Input Error", "Please enter all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Enter valid amount")
        return

    expenses.append((name, amount))
    messagebox.showinfo("Success", "Expense added!")

    name_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

# View expenses
def view_expenses():
    output.delete("1.0", tk.END)

    if not expenses:
        output.insert(tk.END, "No expenses recorded.\n")
    else:
        for i, (name, amount) in enumerate(expenses, start=1):
            output.insert(tk.END, f"{i}. {name} : ₹{amount}\n")

# Total expense
def total_expense():
    total = sum(amount for name, amount in expenses)
    messagebox.showinfo("Total Expense", f"Total = ₹{total}")

# Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("350x400")

# Labels & Entries
tk.Label(root, text="Expense Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

# Buttons
tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="View Expenses", command=view_expenses).pack(pady=5)
tk.Button(root, text="Show Total", command=total_expense).pack(pady=5)

# Output box
output = tk.Text(root, height=10, width=35)
output.pack(pady=10)

root.mainloop()