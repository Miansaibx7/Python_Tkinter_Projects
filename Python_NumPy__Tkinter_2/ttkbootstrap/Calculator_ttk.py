import ttkbootstrap as ttk
import numpy as np

class Functions:
    def add(self, x, y): return x + y
    def subtract(self, x, y): return x - y
    def multiply(self, x, y): return x * y
    def division(self, x, y): return x / y if y != 0 else 'Error'
    def power(self, x, n): return np.power(x, n)
    def trigonometryforsin(self, angle_in_radians): return np.sin(angle_in_radians)
    def trigonometryforcos(self, angle_in_radians): return np.cos(angle_in_radians)
    def trigonometrytan(self, angle_in_radians): return np.tan(angle_in_radians)
    def naturallog(self, x): return np.log(x)

class Calculator:
    def __init__(self, window):
        self.window = window
        self.func = Functions()
        self.expression = ""
        self.window.title('Modern Calculator')
        self.window.geometry('420x400')

        self.entry = ttk.Entry(window, font=('Arial', 26), width=20, justify="right", bootstyle="info")
        self.entry.pack(pady=20, padx=20, fill="x")

        self.frame = ttk.Frame(window)
        self.frame.pack()

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("+", 0, 3), ("log", 0, 4),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("-", 1, 3), (".", 1, 4),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("*", 2, 3), ("ln", 2, 4),
            ("0", 3, 0), ("%", 3, 1), ("Clear", 3, 2), ("/", 3, 3), ("|x|", 3, 4),
            ("x^n", 4, 0), ("sin", 4, 1), ("cos", 4, 2), ("tan", 4, 3), ("=", 4, 4)
        ]

        for (text, row, col) in buttons:
            action = lambda x=text: self.on_button_click(x)
            ttk.Button(self.frame, text=text, width=8, bootstyle="primary", command=action).grid(row=row, column=col, padx=4, pady=4)

    def on_button_click(self, value):
        if value == "=":
            self.calculate_result()
        elif value == "Clear":
            self.clear()
        elif value == "sin":
            self.trig_function(np.sin)
        elif value == "cos":
            self.trig_function(np.cos)
        elif value == "tan":
            self.trig_function(np.tan)
        elif value == "log":
            self.logarithm()
        elif value == "ln":
            self.natural_log()
        elif value == "|x|":
            self.absolute()
        elif value == "%":
            self.percentage()
        elif value == "x^n":
            self.expression += "^"
            self.update_entry()
        else:
            self.expression += str(value)
            self.update_entry()

    def update_entry(self):
        self.entry.delete(0, 'end')
        self.entry.insert('end', self.expression)

    def clear(self):
        self.expression = ""
        self.update_entry()

    def calculate_result(self):
        try:
            expr = self.expression.replace("^", "**")
            result = eval(expr)
            self.expression = str(result)
            self.update_entry()
        except:
            self.expression = ""
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

    def trig_function(self, func):
        try:
            value = float(self.entry.get())
            radians = np.radians(value)
            result = func(radians)
            self.expression = str(result)
            self.update_entry()
        except:
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

    def logarithm(self):
        try:
            value = float(self.entry.get())
            result = np.log10(value)
            self.expression = str(result)
            self.update_entry()
        except:
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

    def natural_log(self):
        try:
            value = float(self.entry.get())
            result = np.log(value)
            self.expression = str(result)
            self.update_entry()
        except:
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

    def absolute(self):
        try:
            value = float(self.entry.get())
            result = abs(value)
            self.expression = str(result)
            self.update_entry()
        except:
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

    def percentage(self):
        try:
            value = float(self.entry.get())
            result = value / 100
            self.expression = str(result)
            self.update_entry()
        except:
            self.entry.delete(0, 'end')
            self.entry.insert('end', "Error")

# Start the app
app = ttk.Window(themename="superhero")  # You can change theme like "superhero", "solar", etc.
Calculator(app)
app.mainloop()
