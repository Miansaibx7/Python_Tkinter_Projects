import tkinter as tk
import numpy as np
import csv

class Numericals:
    pass

# Stock Portfolio Analyzer
# Upload CSV of stock prices
# NumPy for calculating moving average, standard deviation, ROI
# Tkinter GUI for uploading files, showing results, plotting graphs

class Stocks:
    def __init__(self,root):
        self.root = root
        self.root.title("Image Editor")
        self.root.geometry("600x600")





root = tk.Tk()
app = Stocks(root)
root.mainloop()