import tkinter as tk
import numpy as np
import csv
from tkinter import filedialog

class Functions:
    def avge(self,data): return np.mean(data)
    def stand_deviation(self,data): return np.std(data)
    def highest(self,data): return np.max(data)
    def lowest(self,data): return np.min(data)
    def grade_distribution(self,data):
        data = np.array(data)
        gradas = {
            'A' : np.sum(data >= 90),
            'B' : np.sum((data >= 80) & (data < 90)),
            'C' : np.sum((data >= 70) & (data < 80)),
            'D' : np.sum((data >= 60) & (data < 70)),
            'F' : np.sum(data < 60)
        } 
        return gradas
    
root = tk.Tk()
class Student:
    def __init__(self,root):
        self.root = root
        self.func = Functions()
        self.root.title("Student Marks Analyzer")
        self.root.geometry('700x700')
        self.grades_list = []

# label and Text
        self.label_ = tk.Label(root,text="Student Marks Analyzer",font=('Arial',20))
        self.label_.pack()
        self.text_ = tk.Text(root,width=30,height=6,font=('Arial',20))
        self.text_.pack()

# Buttons
        self.btn_avge = tk.Button(root,text='Average',font=('Arial',12),command=self.avg,width=9)
        self.btn_avge.pack(pady=8)
        self.btn_high = tk.Button(root,text='Highest',font=('Arial',12),command=self.high,width=9)
        self.btn_high.pack(pady=8)
        self.btn_low = tk.Button(root,text='Lowest',font=('Arial',12),command=self.low,width=9)
        self.btn_low.pack(pady=8)
        self.btn_grade = tk.Button(root,text='Grades',font=('Arial',12),command=self.grades,width=9)
        self.btn_grade.pack(pady=8)
        self.btn_clear = tk.Button(root,text='Clear',font=('Arial',12),command=self.clear,width=9)
        self.btn_clear.pack(pady=8)
        self.btn_save = tk.Button(root,text='Save/File',font=('Arial',12),command=self.Save,width=9)
        self.btn_save.pack(pady=8)
        self.btn_load = tk.Button(root,text='Open/File',font=('Arial',12),command=self.load,width=9)
        self.btn_load.pack(pady=8)

# Result _label
        self.result_label = tk.Label(root,text='',font=('Arial',12),fg='blue')
        self.result_label.pack()
        
    def avg(self):
        try:
         nums = self.text_.get('1.0',tk.END).strip().split('\n')
         data = np.array([float(num)for num in nums if num.strip()!=''])#strip() end whitespace # Splits into list of lines
         result = self.func.avge(data)
         self.result_label.config(text=f'Average : {result:.2f}')
        except:
            self.result_label.config(text='Invaild,values try again')
    def high(self):
        try:
          nums = self.text_.get('1.0',tk.END).strip().split('\n')
          data = np.array([float(num) for num in nums if num.strip() !=''])
          result = self.func.highest(data)
          self.result_label.config(text=f'Highest :{result}')
        except:
            self.result_label.config(text=f'Invaild,Error try again')
    def low(self):
        try:
         nums = self.text_.get('1.0',tk.END).strip().split('\n')
         data = np.array([float(num) for num in nums if num.strip()!=''])
         result = self.func.lowest(data)
         self.result_label.config(text=f'Lowest: {result}')
        except:
           self.result_label.config(text='Error')
    
    def grades(self):
        try:
            nums = self.text_.get('1.0',tk.END).strip().split('\n')
            data = [float(num)for num in nums if num.strip() !='']
            result = self.func.grade_distribution(data)
            grade_text = '\n'.join([f"{k}:{v}"for k,v in result.items()])
            self.result_label.config(text=f"Grade Distribution:\n{grade_text}")
        except:
            self.result_label.config(text="Invalid input for grades.")

    def clear(self):
        self.text_.delete('1.0',tk.END)
        self.result_label.config(text='')

    def Save(self):
        try:
           file_path = filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[('CSV Files', '*.csv')])
           if file_path:
              show_data = self.text_.get('1.0',tk.END).strip().split('\n')
              data = [float(num) for num in show_data if num.strip() != '']
              with open (file_path,mode='w',newline='') as file:
                 writer = csv.writer(file)
                 for value in data:
                    writer.writerow([value])
                 self.result_label.config(text="Data saved to CSV.")
        except:
               self.result_label.config(text="Error saving file.")
    
    def load(self):
        file_path = filedialog.askopenfilename(defaultextension='.csv',filetypes=[('CSV Files', '*.csv')])
        try:
         if file_path:
            with open (file_path,'r') as file:
                reader = csv.reader(file)
                value = [row[0]for row in reader if row]
                self.text_.delete('1.0', tk.END)
                self.text_.insert(tk.END,'\n'.join(value))
                self.result_label.config(text="File loaded successfully.")
        except:
            self.result_label.config(text="Error loading file.")

app = Student(root)
root.mainloop()