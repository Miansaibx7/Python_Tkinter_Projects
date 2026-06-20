import tkinter as tk
import numpy as np
from tkinter import filedialog
import csv
import json

class Functions:
    def avge(self,close_prices):return np.mean(close_prices)
    def moving_avge(self,close_prices):return np.convolve(close_prices,np.ones(5)/5, mode='valid')
    def changes(self,close_prices): return np.diff(close_prices) / close_prices[:-1] * 100

root = tk.Tk()
class Stock:
    def __init__(self,root):
        self.root = root
        self.func = Functions()
        self.root.title('Stock Price Analyzer')
        self.root.geometry('600x600')
# Labels
        self.label_stock = tk.Label(root,text="Enter Stock Prices",font=('Arial',14))
        self.label_stock.pack(pady=4)
# Text Entry
        self.text_stock = tk.Text(root,font=('Arial',12),width=50,height=15)
        self.text_stock.pack(pady=5)
# Frame for buttons
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack()
# Buttons
        self.btn_enter = tk.Button(self.btn_frame,text="Submit",font=('Arial',14),command=self.submit,width=10)
        self.btn_enter.grid(row=0,column=0,pady=5)

        self.btn_avge = tk.Button(self.btn_frame,text="Average",font=('Arial',14),command=self.average,width=10)
        self.btn_avge.grid(row=0,column=1,pady=5)

        self.btn_moving_avg = tk.Button(self.btn_frame,text="Moving Avg",font=('Arial',14),command=self.moving_avge,width=10)
        self.btn_moving_avg.grid(row=1,column=0,pady=5)

        self.btn_changes = tk.Button(self.btn_frame,text="Changes",font=('Arial',14),command=self.changes,width=10)
        self.btn_changes.grid(row=1,column=1,pady=5)

        self.btn_save = tk.Button(self.btn_frame,text="Save/File",font=('Arial',14),command=self.save,width=10)
        self.btn_save.grid(row=2,column=0,pady=5)

        self.btn_load = tk.Button(self.btn_frame,text="Load/File",font=('Arial',14),command=self.load,width=10)
        self.btn_load.grid(row=2,column=1,pady=5)

        self.btn_clear = tk.Button(self.btn_frame,text="Clear",font=('Arial',14),command=self.clear,width=10)
        self.btn_clear.grid(row=3,column=0,columnspan=2,pady=5)
    # Result:
        self.result_label = tk.Label(root,text='',font=('Arial',16),fg='blue')
        self.result_label.pack()

    def submit(self):
      try:
          stocks = self.text_stock.get('1.0', tk.END).strip().split('\n')
          stock = [float(s) for s in stocks if s.strip() != '']
          if not stock:
             self.result_label.config(text="Please enter at least one price.")
          else:
             self.result_label.config(text=f"{len(stock)} stock prices submitted.")
      except:
          self.result_label.config(text="Invalid input. Please enter numbers only.")


    def save(self):
       file_path = filedialog.asksaveasfilename(defaultextension="csv",filetypes=[('CSV File','*.csv'),('JSON File','*.json')])
       try:
          stocks = self.text_stock.get('1.0',tk.END).strip().split('\n')
          stock = [float(s)for s in stocks if s.strip() != '']
          if file_path.endswith('.csv'):
            with open(file_path,'w',newline='') as file:
               writer = csv.writer(file)
               writer.writerow(['Price'])
               for price in stock:
                  writer.writerow([price])
          elif file_path.endswith('.json'):
             with open(file_path,'w') as file:
                json.dump(stock,file)
          self.result_label.config(text='Data Saved')
       except:
          self.result_label.config(text='Save Failed')
             
             
    def load (self):
       file_path = filedialog.askopenfilename(defaultextension='csv',filetypes=[('CSV File','*.csv'),('JSON File','*.json')])
       try:
          data = []
          if file_path.endswith('.csv'):
              with open(file_path, 'r') as file:
                  reader = csv.reader(file)
                  next(reader)  # Skip header
                  for row in reader:
                      if row: data.append(row[0])
          elif file_path.endswith('.json'):
             with open (file_path, 'r') as file:
                data = json.load(file)

          self.text_stock.delete('1.0',tk.END)
          self.text_stock.insert(tk.END, '\n'.join(map(str,data)))
          self.result_label.config(text="Data Loaded")
       except:
          self.result_label.config(text="Load Failed")
                
    def average(self):
        try:
         stocks = self.text_stock.get('1.0',tk.END).strip().split('\n')
         stock  = np.array([float(s) for s in stocks if s.strip() != ''])
         result = self.func.avge(stock)
         self.result_label.config(text=f'Average Stock: {np.round(result,2)}')
        except:
            self.result_label.config(text='Invaild,Try Again')

    def moving_avge(self):
        try:
          stocks = self.text_stock.get('1.0',tk.END).strip().split('\n')
          stock = np.array([float(s) for s in stocks if s.strip() != ''])
          result = self.func.moving_avge(stock)
          self.result_label.config(text=f'Moving Average: {np.round(result,2)}')
        except:
            self.result_label.config(text='Invaild,Try Again')

    def changes(self):
        try:
         stocks = self.text_stock.get('1.0',tk.END).strip().split('\n')
         stock = np.array([float(s)for s in stocks if s.strip()!= ''])
         result = self.func.changes(stock)
         self.result_label.config(text=f'Daily % Changes: {np.round(result, 2)}')
        except:
            self.result_label.config(text='Invaild,Try Again')

    def clear(self):
       self.text_stock.delete('1.0', tk.END)
       self.result_label.config(text='')

app = Stock(root)
root.mainloop()

