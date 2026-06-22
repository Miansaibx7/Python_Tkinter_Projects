import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
import numpy as np
from datetime import datetime

# Numpy function class
class Functions:
    def average(self, data): return np.mean(data)
    def standard_deviation(self, data): return np.std(data)
    def highest(self, data): return np.max(data)
    def lowest(self, data): return np.min(data)
    def gradedistribution(self, data):
        grade = {
            'A': np.sum(data >= 90),
            'B': np.sum((data >= 80) & (data < 90)),
            'C': np.sum((data >= 70) & (data < 80)),
            'D': np.sum((data >= 60) & (data < 70))
        }
        return grade

# Main Window
root = ttk.Window(themename="cosmo")  # You can change theme here
root.title("Student Marks Analyzer")
root.geometry("400x500")

class Student:
    def __init__(self, root):
        self.root = root
        self.fun = Functions()
        self.Created_at = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")

        self.mark_list = []

        # Title Label
        self.label = ttk.Label(root, text="Student Marks Analyzer", font=("Arial", 18, "bold"), anchor="center")
        self.label.pack(pady=(20, 10))

        # Entry for marks
        self.entry = ttk.Entry(root, font=("Arial", 14))
        self.entry.pack(fill="x", padx=20, pady=10, ipady=5)

        # Buttons Frame
        self.button_frame = ttk.Frame(root)
        self.button_frame.pack(pady=10)

        self.add_button = ttk.Button(self.button_frame, text="Add Marks", bootstyle=SUCCESS, command=self.add)
        self.add_button.pack(side=LEFT, padx=10)

        self.analyze_button = ttk.Button(self.button_frame, text="Analyze Marks", bootstyle=INFO, command=self.analyzer)
        self.analyze_button.pack(side=LEFT, padx=10)

        # Output label
        self.result_label = ttk.Label(root, text="", font=("Arial", 12), anchor="w", justify="left", wraplength=350)
        self.result_label.pack(fill="both", padx=20, pady=20, expand=True)

    def add(self):
        try:
            mark = float(self.entry.get())
            if 0 <= mark <= 100:
                self.mark_list.append(mark)
                messagebox.showinfo("Success", f"Marks {mark} added!")
                self.entry.delete(0, ttk.END)
            else:
                messagebox.showwarning("Invalid", "Please enter marks between 0 and 100.")
        except:
            messagebox.showerror("Error", "Please enter a valid number.")

    def analyzer(self):
        if not self.mark_list:
            messagebox.showerror("No Data", "No marks to analyze!")
            return

        data = np.array(self.mark_list)
        avg = self.fun.average(data)
        std = self.fun.standard_deviation(data)
        high = self.fun.highest(data)
        low = self.fun.lowest(data)
        grd = self.fun.gradedistribution(data)

        report = (
            f"Total Students: {len(data)}\n"
            f"Average Marks: {avg:.2f}\n"
            f"Standard Deviation: {std:.2f}\n"
            f"Highest Marks: {high}\n"
            f"Lowest Marks: {low}\n"
            f"\nGrade Distribution:\n"
            f"A: {grd['A']}\n"
            f"B: {grd['B']}\n"
            f"C: {grd['C']}\n"
            f"D: {grd['D']}\n"
            f"\nReport Time: {self.Created_at}"
        )
        self.result_label.config(text=report)

# Create App
app = Student(root)
root.mainloop()
