import tkinter as tk

# --- Functions ---
def press(key):
    entry_var.set(entry_var.get() + key)

def calculate():
    try:
        result = eval(entry_var.get())
        entry_var.set(str(result))
    except:
        entry_var.set("Error")

def clear():
    entry_var.set("")

# --- Main Window ---
root = tk.Tk()
root.title("Calculator")
root.geometry("290x370")
root.resizable(False, False)

# --- Entry Display ---
entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, font=("Consolas", 20), justify="right")
entry.pack(fill="x", padx=10, pady=10)

# --- Buttons ---
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

frame = tk.Frame(root)
frame.pack()

for r, row in enumerate(buttons):
    for c, btn in enumerate(row):
        if btn == "=":
            action = calculate
        else:
            action = lambda x=btn: press(x)
        tk.Button(frame, text=btn, command=action, font=("Arial", 14), width=5, height=2).grid(row=r, column=c, padx=3, pady=3)

# Clear button
clear_btn = tk.Button(root, text="Clear", command=clear, font=("Arial", 14))
clear_btn.pack(fill="x", padx=10, pady=5)

root.mainloop()
