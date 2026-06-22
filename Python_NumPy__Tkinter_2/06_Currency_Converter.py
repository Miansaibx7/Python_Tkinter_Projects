import tkinter as tk
import numpy as np

root = tk.Tk()

class Currency:
    def __init__(self,root):
        self.root = root
        self.root.title("Currency")
        self.root.geometry('400x500')

# Data:
        self.curreny_list = ['USD', 'EUR', 'GBP', 'PKR']
        self.rates = np.array([1.0, 0.92, 0.78, 280.5])

# Heading Label:
        self.labelshow = tk.Label(root, text="Currency Converter", font=("Arial", 20))
        self.labelshow.pack(pady=10)

# Entry
        self.entryamount = tk.Entry(root, font=('Arial', 18), justify='left', relief="sunken")
        self.entryamount.pack(fill="y", padx=5, pady=3, ipadx=5, ipady=3)

# Dropdowns:
        self.from_currency = tk.StringVar(value="USD")
        self.to_currency = tk.StringVar(value="PKR")

# Label:
        tk.Label(root, text="From Currency").pack()

# OptionMenu:
        self.dropdown_from = tk.OptionMenu(root, self.from_currency, *self.curreny_list)
        self.dropdown_from.pack()

# Label:
        tk.Label(root, text="To Currency").pack()

# OptionMenu
        self.dropdown_to = tk.OptionMenu(root, self.to_currency, *self.curreny_list)
        self.dropdown_to.pack()

# Button:
        self.btn_convert = tk.Button(root, text="Convert", font=("Arial", 12), command=self.convert_currency, width=10)
        self.btn_convert.pack(pady=10)

# Result:
        self.result_label = tk.Label(root, text="", font=("Arial", 16), fg="blue")
        self.result_label.pack(pady=10)

    def convert_currency(self):
        try:
            amount = float(self.entryamount.get())
            from_idx = self.curreny_list.index(self.from_currency.get())
            to_idx = self.curreny_list.index(self.to_currency.get())

            convert = amount *(self.rates[to_idx]/self.rates[from_idx])
            self.result_label.config(text=f'{convert:.2f} {self.to_currency.get()}')
        except ValueError:
            self.result_label.config(text="Invalid input!")

app = Currency(root)
root.mainloop()