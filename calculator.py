import tkinter as tk

root = tk.Tk()
root.title("My Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#202124")

expression = ""

def press(value):
    global expression
    expression += str(value)
    display.set(expression)

def clear():
    global expression
    expression = ""
    display.set("")

def calculate():
    global expression
    try:
        result = eval(expression)
        display.set(str(result))
        expression = str(result)
    except:
        display.set("Error")
        expression = ""

display = tk.StringVar()

entry = tk.Entry(
    root,
    textvariable=display,
    font=("Arial", 25),
    bg="#303134",
    fg="white",
    justify="right",
    bd=0
)
entry.pack(fill="both", padx=15, pady=25, ipady=15)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["="]
]

for row in buttons:
    frame = tk.Frame(root, bg="#202124")
    frame.pack(expand=True, fill="both")

    for btn in row:
        if btn == "=":
            color = "#34A853"
        elif btn in ["+", "-", "*", "/", "C"]:
            color = "#5F6368"
        else:
            color = "#3C4043"

        command = (
            clear if btn == "C"
            else calculate if btn == "="
            else lambda x=btn: press(x)
        )

        tk.Button(
            frame,
            text=btn,
            font=("Arial", 20, "bold"),
            bg=color,
            fg="white",
            bd=0,
            command=command
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=4,
            pady=4
        )

root.mainloop()