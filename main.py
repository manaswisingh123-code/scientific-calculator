import tkinter as tk
import math

# ---------------- Functions ---------------- #

def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + str(value))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def sqrt():
    try:
        result = math.sqrt(float(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def square():
    try:
        result = float(entry.get()) ** 2
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def sin():
    try:
        result = math.sin(math.radians(float(entry.get())))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def cos():
    try:
        result = math.cos(math.radians(float(entry.get())))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def tan():
    try:
        result = math.tan(math.radians(float(entry.get())))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def log():
    try:
        result = math.log10(float(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def ln():
    try:
        result = math.log(float(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("500x550")
root.resizable(False, False)

# ---------------- Display ---------------- #

entry = tk.Entry(
    root,
    font=("Arial", 20),
    justify="right",
    bd=10
)

entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

# ---------------- Buttons ---------------- #

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3), ("√", 1, 4),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3), ("x²", 2, 4),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), ("sin", 3, 4),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3), ("cos", 4, 4),
    ("π", 5, 0), ("e", 5, 1), ("^", 5, 2), ("tan", 5, 3), ("log", 5, 4),
    ("ln", 6, 0)
]

for text, row, col in buttons:

    if text == "=":
        btn = tk.Button(root, text=text, width=8, height=3, command=calculate)

    elif text == "√":
        btn = tk.Button(root, text=text, width=8, height=3, command=sqrt)

    elif text == "x²":
        btn = tk.Button(root, text=text, width=8, height=3, command=square)

    elif text == "sin":
        btn = tk.Button(root, text=text, width=8, height=3, command=sin)

    elif text == "cos":
        btn = tk.Button(root, text=text, width=8, height=3, command=cos)

    elif text == "tan":
        btn = tk.Button(root, text=text, width=8, height=3, command=tan)

    elif text == "log":
        btn = tk.Button(root, text=text, width=8, height=3, command=log)

    elif text == "ln":
        btn = tk.Button(root, text=text, width=8, height=3, command=ln)

    elif text == "π":
        btn = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=lambda: click(math.pi)
        )

    elif text == "e":
        btn = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=lambda: click(math.e)
        )

    elif text == "^":
        btn = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=lambda: click("**")
        )

    else:
        btn = tk.Button(
            root,
            text=text,
            width=8,
            height=3,
            command=lambda t=text: click(t)
        )

    btn.grid(row=row, column=col, padx=5, pady=5)

# ---------------- Clear Button ---------------- #

clear_btn = tk.Button(
    root,
    text="C",
    width=45,
    height=2,
    command=clear
)

clear_btn.grid(row=7, column=0, columnspan=5, padx=5, pady=10)

# ---------------- Run ---------------- #

root.mainloop()