"""
Simple + Scientific Calculator
Built using Python Tkinter
"""

from tkinter import *
import math

# ---------------- Window Setup ----------------
window = Tk()
window.title("Simple + Scientific Calculator")
window.configure(padx=10, pady=10)

# ---------------- Helper Functions ----------------
def getValue():
    a = float(entry1.get())
    b = float(entry2.get())
    return a, b

def showResult(value):
    entry3.delete(0, END)
    entry3.insert(0, value)

def clearAll():
    entry1.delete(0, END)
    entry2.delete(0, END)
    entry3.delete(0, END)

# ---------------- Simple Calculator Operations ----------------
def Add():
    a, b = getValue()
    showResult(a + b)

def Sub():
    a, b = getValue()
    showResult(a - b)

def Mul():
    a, b = getValue()
    showResult(a * b)

def Div():
    try:
        a, b = getValue()
        showResult(a / b)
    except ZeroDivisionError:
        showResult("Error")

def Modulo():
    a, b = getValue()
    showResult(a % b)

# ---------------- Scientific Calculator Operations ----------------
def cal(func):
    try:
        value = float(entry1.get())

        if func == math.factorial:
            value = int(value)

        result = func(value)

        entry2.delete(0, END)
        showResult(result)

    except Exception:
        showResult("Error")

# ---------------- Title ----------------
title = Label(
    window,
    text="Simple + Scientific Calculator",
    font=("Arial", 16, "bold")
)
title.grid(row=0, column=0, columnspan=5, pady=10)

# ---------------- Labels ----------------
label1 = Label(window, text="Enter First Value", font=12)
label2 = Label(window, text="Enter Second Value", font=12)
label3 = Label(window, text="Result", font=12)

label1.grid(row=1, column=0)
label2.grid(row=2, column=0)
label3.grid(row=3, column=0)

# ---------------- Entries ----------------
entry1 = Entry(window, font=14, justify="right")
entry2 = Entry(window, font=14, justify="right")
entry3 = Entry(window, font=14, justify="right")

entry1.grid(row=1, column=1, padx=10)
entry2.grid(row=2, column=1, padx=10)
entry3.grid(row=3, column=1, padx=10)

# ---------------- Simple Calculator Buttons ----------------
Button(window, text="ADD", width=10, bg="blue", fg="white", command=Add).grid(row=1, column=4)
Button(window, text="SUB", width=10, bg="blue", fg="white", command=Sub).grid(row=2, column=4)
Button(window, text="MUL", width=10, bg="blue", fg="white", command=Mul).grid(row=3, column=4)
Button(window, text="DIV", width=10, bg="blue", fg="white", command=Div).grid(row=4, column=4)
Button(window, text="MOD", width=10, bg="blue", fg="white", command=Modulo).grid(row=5, column=4)

# ---------------- Scientific Calculator Buttons ----------------
Button(window, text="SIN", width=10, bg="blue", fg="white",
       command=lambda: cal(math.sin)).grid(row=1, column=2, padx=5, pady=5)

Button(window, text="COS", width=10, bg="blue", fg="white",
       command=lambda: cal(math.cos)).grid(row=1, column=3, padx=5, pady=5)

Button(window, text="TAN", width=10, bg="blue", fg="white",
       command=lambda: cal(math.tan)).grid(row=2, column=2, padx=5, pady=5)

Button(window, text="LOG", width=10, bg="blue", fg="white",
       command=lambda: cal(math.log)).grid(row=2, column=3, padx=5, pady=5)

Button(window, text="LOG10", width=10, bg="blue", fg="white",
       command=lambda: cal(math.log10)).grid(row=3, column=2, padx=5, pady=5)

Button(window, text="SQRT", width=10, bg="blue", fg="white",
       command=lambda: cal(math.sqrt)).grid(row=3, column=3, padx=5, pady=5)

Button(window, text="FACT", width=10, bg="blue", fg="white",
       command=lambda: cal(math.factorial)).grid(row=4, column=2, padx=5, pady=5)

Button(window, text="DEG", width=10, bg="blue", fg="white",
       command=lambda: cal(math.degrees)).grid(row=4, column=3, padx=5, pady=5)

Button(window, text="RAD", width=10, bg="blue", fg="white",
       command=lambda: cal(math.radians)).grid(row=5, column=2, padx=5, pady=5)

Button(window, text="ROUND", width=10, bg="blue", fg="white",
       command=lambda: cal(lambda x: round(x, 2))).grid(row=5, column=3, padx=5, pady=5)

# ---------------- Control Buttons ----------------
Button(window, text="CLEAR", width=10, bg="red", fg="white",
       command=clearAll).grid(row=6, column=1, pady=10)

Button(window, text="EXIT", width=10, bg="red", fg="white",
       command=window.destroy).grid(row=6, column=2, pady=10)

# ---------------- Main Loop ----------------
window.mainloop()
