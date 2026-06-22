import tkinter as tk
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

window = tk.Tk()

class Calculator:
    def __init__(self, window):
        self.window = window
        self.func = Functions()
        self.window.title('Calculator')
        self.expression = ""
        self.window.geometry('380x400')

        self.entry = tk.Entry(window, font=('Arial', 30), width=26, relief="ridge", borderwidth=8, justify="right")
        self.entry.pack(fill="both", ipadx=8, ipady=6, padx=10, pady=10)

        self.frame = tk.Frame(window)
        self.frame.pack()

        # Buttons
        self.button1 = tk.Button(self.frame, text="1", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(1))
        self.button1.grid(row=2, column=0)

        self.button2 = tk.Button(self.frame, text="2", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(2))
        self.button2.grid(row=2, column=1)

        self.button3 = tk.Button(self.frame, text="3", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(3))
        self.button3.grid(row=2, column=2)

        self.button4 = tk.Button(self.frame, text="4", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(4))
        self.button4.grid(row=1, column=0)

        self.button5 = tk.Button(self.frame, text="5", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(5))
        self.button5.grid(row=1, column=1)

        self.button6 = tk.Button(self.frame, text="6", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(6))
        self.button6.grid(row=1, column=2)

        self.button7 = tk.Button(self.frame, text="7", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(7))
        self.button7.grid(row=0, column=0)

        self.button8 = tk.Button(self.frame, text="8", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(8))
        self.button8.grid(row=0, column=1)

        self.button9 = tk.Button(self.frame, text="9", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(9))
        self.button9.grid(row=0, column=2)

        self.buttonClear = tk.Button(self.frame, text="Clear", width=5, height=2, font=("Arial", 14), command=self.Clear)
        self.buttonClear.grid(row=3, column=0)

        self.buttonpercantage = tk.Button(self.frame, text="%", width=5, height=2, font=("Arial", 14), command=self.Percantage)
        self.buttonpercantage.grid(row=3, column=1)

        self.button0 = tk.Button(self.frame, text="0", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons(0))
        self.button0.grid(row=3, column=2)

        self.buttonadd = tk.Button(self.frame, text="+", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons('+'))
        self.buttonadd.grid(row=0, column=3)

        self.buttonsubtract = tk.Button(self.frame, text="-", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons('-'))
        self.buttonsubtract.grid(row=1, column=3)

        self.buttondivide = tk.Button(self.frame, text="/", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons('/'))
        self.buttondivide.grid(row=2, column=3)

        self.buttonmultiply = tk.Button(self.frame, text="*", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons('*'))
        self.buttonmultiply.grid(row=3, column=3)

        self.buttonequal = tk.Button(self.frame, text="=", width=5, height=2, font=("Arial", 14), command=self.Equal)
        self.buttonequal.grid(row=4, column=0)

        self.buttonsquare = tk.Button(self.frame, text="x^n", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons('^'))
        self.buttonsquare.grid(row=4, column=1)

        self.buttonsin = tk.Button(self.frame, text="sin", width=5, height=2, font=("Arial", 14), command=self.Sin)
        self.buttonsin.grid(row=4, column=2)

        self.buttoncos = tk.Button(self.frame, text="cos", width=5, height=2, font=("Arial", 14), command=self.Cos)
        self.buttoncos.grid(row=4, column=3)

        self.buttontan = tk.Button(self.frame, text="tan", width=5, height=2, font=("Arial", 14), command=self.Tan)
        self.buttontan.grid(row=4, column=4)

        self.buttonlog = tk.Button(self.frame, text="log", width=5, height=2, font=("Arial", 14), command=self.Log)
        self.buttonlog.grid(row=0, column=4)

        self.buttondecimal = tk.Button(self.frame, text=".", width=5, height=2, font=("Arial", 14), command=lambda: self.Buttons("."))
        self.buttondecimal.grid(row=1, column=4)

        self.buttonln = tk.Button(self.frame, text="ln", width=5, height=2, font=("Arial", 14), command=self.Ln)
        self.buttonln.grid(row=2, column=4)

        self.buttonabsalot = tk.Button(self.frame, text="|x|", width=5, height=2, font=("Arial", 14), command=self.Absolute)
        self.buttonabsalot.grid(row=3, column=4)

    # Functions for button actions:
    def Buttons(self, value):
        self.expression += str(value)
        self.entry.delete(0, tk.END)
        self.entry.insert(tk.END, self.expression)

    def Clear(self):
        self.expression = ""
        self.entry.delete(0, tk.END)

    def Equal(self):
        try:
            expression = self.expression.replace('^', '**')  # Replace ^ with ** for power
            result = eval(expression)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")
            self.expression = ""

    def Sin(self):
        try:
            value = float(self.entry.get())
            radians = np.radians(value)
            result = self.func.trigonometryforsin(radians)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Cos(self):
        try:
            value = float(self.entry.get())
            radians = np.radians(value)
            result = self.func.trigonometryforcos(radians)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Tan(self):
        try:
            value = float(self.entry.get())
            radians = np.radians(value)
            result = self.func.trigonometrytan(radians)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Log(self):
        try:
            value = float(self.entry.get())
            result = self.func.naturallog(value)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Percantage(self):
        try:
            value = float(self.entry.get())
            result = value / 100  # Correct percentage calculation
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Ln(self):
        try:
            value = float(self.entry.get())
            result = np.log(value)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def Absolute(self):
        try:
            value = float(self.entry.get())
            result = abs(value)
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, str(result))
            self.expression = str(result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

cal = Calculator(window)
window.mainloop()
