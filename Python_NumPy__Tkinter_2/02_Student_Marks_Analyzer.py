import tkinter as tk
from tkinter import messagebox
import numpy as np
#import json
from datetime import datetime

# Numpy fuction class

class Functions:
    def average(self,data): return np.mean(data)
    def standard_deviation(self,data): return np.std(data)
    def highest(self,data): return np.max(data)
    def lowest(self,data): return np.min(data)
    def gradedistribution(self,data):
        grade = {
            'A' : np.sum(data >=90),
            'B' : np.sum((data >=80) & (data < 90)),
            'C' : np.sum((data >=70) & (data < 80)),
            'D' : np.sum((data >=60) & (data < 70))
        } 
        return grade
root = tk.Tk()

class Student:
    def __init__(self,root):
        self.root = root
        self.fun  = Functions()
        self.root.title("Student-Marks-Analyzer")
        self.root.geometry("380x430")
        self.Created_at = datetime.now().strftime("%Y-%m-%d  %I:%M:%S %p")

        self.mark_list = []
        
# Label
        self.label = tk.Label(root,text="Student_Marks_Analyzer",font=("Arial",20),fg="#080808",)
        self.label.pack()
# Entry
        self.entry = tk.Entry(root,font=("Ink Free",15),width=25,justify='left',relief="ridge",borderwidth=8,)
        self.entry.pack(fill="both",ipadx=8,ipady=10,padx=7,pady=4)

# Buttons
        # self.button = tk.Button(root,text="Submit",width=10,height=2,font=("Arial",10),command="",)
        # self.button.pack()
# button add marks
        self.button = tk.Button(root,text="Add Marks",width=10,height=2,font=("Arial",10),command=self.add)
        self.button.pack()
# button "Analyze Marks"
        self.button = tk.Button(root,text="Analyze Marks",width=10,height=2,font=("Arial",10),command=self.analyzer,)
        self.button.pack()
# label
        self.result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
        self.result_label.pack()

# FUNCTION FOR ADD BUTTON 

    def add(self):
        try:
            mark = float(self.entry.get())
            if 0 <= mark <= 100:
                self.mark_list.append(mark)
                messagebox.showinfo("Success ",f"Marks {mark} added!")
                self.entry.delete(0,tk.END)
            else:
                messagebox.showwarning("Invalid", "Please enter marks between 0 and 100.")
        except:
            messagebox.showerror("Error","Please enter a valid number.")

    def analyzer(self):
        if not self.mark_list:
            messagebox.showerror("No Data","No marks to analyze!")
            return
        
        data = np.array(self.mark_list)

        avg   = self.fun.average(data)
        std   = self.fun.standard_deviation(data)
        high  = self.fun.highest(data)
        low   = self.fun.lowest(data)
        grd   = self.fun.gradedistribution(data)

        report =(
            f"Total Student:{len(data)}\n"
            f'Average Marks:{avg:2f}\n'
            f'Standard Devivation:{std:2f}\n'
            f'Highest Marks:{high}\n'
            f'Lowest Marks:{low}\n'
            f"Grade Distribution:\n"
            f"A:{grd['A']}\n"
            f'B:{grd['B']}\n'
            f'C:{grd['C']}\n'
            f'D:{grd['D']}\n'
            f'Time:{self.Created_at}'
        )
        self.result_label.config(text=report)

stud = Student(root)
root.mainloop()