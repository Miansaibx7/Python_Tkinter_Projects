import tkinter as tk
import numpy as np

class Functions:
    def mean(self,data): return np.mean(data)
    def high(self,data): return np.max(data)
    def low(self,data): return np.min(data)

root = tk.Tk()
class BMI:
    def __init__(self,root):
        self.root = root
        self.func = Functions()
        self.root.title("BMI Calculator")
        self.root.geometry("600x600")

        self.label_text = tk.Label(root,text="BMI Calculate",font=("Arial",15)).pack()
# Text_widget
        self.text_widget = tk.Text(root,height=5, width=30,font=("Arial",20))
        self.text_widget.pack()
# Buttons 
        self.btn_avg = tk.Button(root,text="Average",font=('Arial',11),width=9,command=self.avg)
        self.btn_avg.pack(pady=8)

        self.btn_high = tk.Button(root,text="High",font=('Arial',11),width=9,command=self.high)
        self.btn_high.pack(pady=8)

        self.btn_low = tk.Button(root,text="Low",font=('Arial',11),width=9,command=self.low)
        self.btn_low.pack(pady=8)

        self.btn_clear = tk.Button(root,text="Clear",font=('Arial',11),width=9,command=self.clear)
        self.btn_clear.pack(pady=8)

        self.btn_reset = tk.Button(root,text="Reset",font=('Arial',11),width=9,command=self.reset)
        self.btn_reset.pack(pady=8)

# Result Label
        self.result_label = tk.Label(root,text="",fg='blue')
        self.result_label.pack()
    
    def avg(self):
        try:
            lines = self.text_widget.get('1.0',tk.END).strip().split('\n')
            data = np.array([float(line) for line in lines if line.strip()])
            result = self.func.mean(data)
            self.result_label.config(text=f'Average BMI: {result:.2f}')
        except:
            self.result_label.config(text='Invalid input for BMI')
    def high(self):
        try:                            #strip() end whitespace
          lines = self.text_widget.get('1.0',tk.END).strip().split('\n') # Splits into list of lines
          data = np.array([float(line) for line in lines if line.strip()])
          result = self.func.high(data)
          self.result_label.config(text=f"Highest BMI: {result:.2f}")
        except:
            self.result_label.config(text='Invalid input for BMI')
    def low(self):
        try:
            lines = self.text_widget.get('1.0',tk.END).strip().split('\n')
            data = np.array([float(line) for line in lines if line.strip()])
            result = self.func.low(data)
            self.result_label.config(text=f'Lowest BMI: {result:.2f}')
        except:
            self.result_label.config(text= "Invalid input for BMI")

    def clear(self):
        self.text_widget.delete('1.0',tk.END)
        self.result_label.config(text="")

    def reset(self):
        self.clear()

app = BMI(root)
root.mainloop()