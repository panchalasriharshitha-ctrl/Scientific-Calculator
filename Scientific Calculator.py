import tkinter as tk
import math
import re

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("390x680")
root.resizable(False, False)
root.configure(bg="#171717")

expression = ""
display = tk.StringVar()

# Display expression
def press(value):
    global expression

    if value == "π":
        expression += "pi"
    elif value == "√":
        expression += "sqrt("
    elif value == "x²":
        expression += "**2"
    elif value == "sin":
        expression += "sin("
    elif value == "cos":
        expression += "cos("
    elif value == "tan":
        expression += "tan("
    elif value == "log":
        expression += "log10("
    elif value == "ln":
        expression += "log("
    elif value == "%":
        expression += "/100"
    else:
        expression += str(value)

    display.set(expression)

def clear():
    global expression
    expression = ""
    display.set("")

def delete():
    global expression
    expression = expression[:-1]
    display.set(expression)

def calculate():
    global expression

    try:
        allowed = (
            "0123456789+-*/(). "
            "abcdefghijklmnopqrstuvwxyz"
        )

        if not expression or not all(
            char in allowed for char in expression
        ):
            raise ValueError("Invalid input")

        if not re.fullmatch(r"[0-9a-zA-Z+\-*/(). ]+", expression):
            raise ValueError("Invalid expression")

        # Scientific functions
        safe_math = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log10": math.log10,
            "log": math.log,
            "pi": math.pi,
            "e": math.e
        }

        result = eval(
            expression,
            {"__builtins__": None},
            safe_math
        )

        if isinstance(result, complex) or not math.isfinite(result):
            raise ValueError("Invalid result")

        display.set(str(round(result, 10)))
        expression = str(round(result, 10))

    except Exception:
        display.set("Error")
        expression = ""

# Display screen
entry = tk.Entry(
    root,
    textvariable=display,
    font=("Arial", 23),
    bg="#252525",
    fg="#00E676",
    insertbackground="white",
    justify="right",
    bd=0
)

entry.pack(fill="both", padx=12, pady=20, ipady=18)

# Scientific buttons
buttons = [
    ["sin", "cos", "tan", "√"],
    ["log", "ln", "π", "x²"],
    ["C", "DEL", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "%", "+"],
    ["="]
]

# Create buttons
for row in buttons:

    frame = tk.Frame(root, bg="#171717")
    frame.pack(expand=True, fill="both")

    for btn in row:

        if btn == "=":
            color = "#00C853"
            fg_color = "black"
        elif btn in ["C", "DEL", "sin", "cos", "tan",
                     "√", "log", "ln", "π", "x²",
                     "(", ")"]:
            color = "#424242"
            fg_color = "#00E676"
        else:
            color = "#292929"
            fg_color = "white"

        if btn == "C":
            command = clear
        elif btn == "DEL":
            command = delete
        elif btn == "=":
            command = calculate
        else:
            command = lambda x=btn: press(x)

        tk.Button(
            frame,
            text=btn,
            font=("Arial", 14, "bold"),
            bg=color,
            fg=fg_color,
            activebackground="#555555",
            activeforeground="white",
            bd=0,
            command=command
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )

root.mainloop()