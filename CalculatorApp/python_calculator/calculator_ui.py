import tkinter as tk
from calculator_display import CalculatorDisplay

class CalculatorUI(CalculatorDisplay):
    def __init__(self, controller):
        self.controller = controller
        self.root = tk.Tk()
        self.root.title("Calculator")
        self.root.geometry("320x520")
        self.root.resizable(False, False)

        self.preview = tk.Label(self.root, text="", anchor="e", font=("Arial", 14))
        self.preview.pack(anchor="e", padx=12, pady=(12, 0))

        self.display = tk.Entry(self.root, font=("Monospaced", 36), justify="right", state="readonly")
        self.display.pack(fill="x", padx=12, pady=(8, 12))
        self.display.insert(0, "0")

        top_row = tk.Frame(self.root)
        top_row.pack(fill="x", padx=12, pady=(0, 8))
        for j, label in enumerate(["AC", "CE", "%", "/"]):
            top_row.grid_columnconfigure(j, weight=1)
            btn = tk.Button(top_row, text=label, font=("Arial", 18),
                            command=lambda l=label: self.on_top(l))
            btn.grid(row=0, column=j, sticky="nsew", padx=3, pady=3)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(expand=True, fill="both", padx=12, pady=(0, 12))

        for j, label in enumerate(["7", "8", "9", "*"]):
            btn = tk.Button(btn_frame, text=label, font=("Arial", 20),
                            command=lambda l=label: self.on_button(l))
            btn.grid(row=0, column=j, sticky="nsew", padx=4, pady=4)

        for j, label in enumerate(["4", "5", "6", "-"]):
            btn = tk.Button(btn_frame, text=label, font=("Arial", 20),
                            command=lambda l=label: self.on_button(l))
            btn.grid(row=1, column=j, sticky="nsew", padx=4, pady=4)

        for j, label in enumerate(["1", "2", "3", "+"]):
            btn = tk.Button(btn_frame, text=label, font=("Arial", 20),
                            command=lambda l=label: self.on_button(l))
            btn.grid(row=2, column=j, sticky="nsew", padx=4, pady=4)

        btn0 = tk.Button(btn_frame, text="0", font=("Arial", 20),
                         command=lambda: self.on_button("0"))
        btn0.grid(row=3, column=0, sticky="nsew", padx=4, pady=4)

        btnDot = tk.Button(btn_frame, text=".", font=("Arial", 20),
                           command=lambda: self.on_button("."))
        btnDot.grid(row=3, column=1, sticky="nsew", padx=4, pady=4)

        btnEq = tk.Button(btn_frame, text="=", font=("Arial", 20),
                          command=lambda: self.on_button("="))
        btnEq.grid(row=3, column=2, columnspan=2, sticky="nsew", padx=4, pady=4)

        for j in range(4):
            btn_frame.grid_columnconfigure(j, weight=1)
        for i in range(4):
            btn_frame.grid_rowconfigure(i, weight=1)

        self.root.bind("<Key>", self.on_key_press)

    def on_key_press(self, event):
        key = event.keysym
        char = event.char

        if key in ("Return", "KP_Enter", "equal"):
            self.controller.calculate_result()
        elif key == "BackSpace":
            self.controller.clear_entry()
        elif key == "Escape":
            self.controller.clear_all()
        elif key == "percent":
            self.controller.on_operator_pressed("%")
        elif char in "0123456789":
            self.controller.on_digit_pressed(char)
        elif char in "+-*/":
            self.controller.on_operator_pressed(char)
        elif char == ".":
            self.controller.on_decimal_pressed()
        elif key == "KP_Delete":
            self.controller.clear_all()
        elif key == "KP_Insert":
            self.controller.clear_entry()

    def on_top(self, label):
        if label == "AC":
            self.controller.clear_all()
        elif label == "CE":
            self.controller.clear_entry()
        elif label == "%":
            self.controller.on_operator_pressed('%')
        elif label == "/":
            self.controller.on_operator_pressed('/')

    def on_button(self, label):
        if label == "=":
            self.controller.calculate_result()
        elif label in "+-*":
            self.controller.on_operator_pressed(label)
        elif label == ".":
            self.controller.on_decimal_pressed()
        else:
            self.controller.on_digit_pressed(label)

    def update_display(self, text):
        self.display.config(state="normal")
        self.display.delete(0, tk.END)
        self.display.insert(0, text)
        self.display.config(state="readonly")

    def update_preview(self, text):
        self.preview.config(text=text)

    def show_error(self, message):
        self.update_display(message)

    def render_display(self):
        self.root.mainloop()
