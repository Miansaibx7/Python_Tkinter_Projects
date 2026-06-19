import numpy as np
import tkinter as tk
from tkinter import filedialog
import csv
import json

class Health:
    def __init__(self,root):
        self.root = root
        self.root.title("Patient Health Monitor")
        self.root.geometry('750x600')
        self.data_patient = {}
# Header
        self.label_text = tk.Label(root,text="Enter Patient Data",font=('Arial',14))
        self.label_text.pack(padx=4,pady=4)
# Frame
        self.frame = tk.Frame(self.root)
        self.frame.pack()
# Entry _ label
        self.label_Name = tk.Label(self.frame,text="Name",font=('Arial',24))
        self.label_Name.grid(row=0,column=0,padx=4,pady=4)
        self.entry_Name = tk.Entry(self.frame,font=('Arial',18),width=14,)
        self.entry_Name.grid(row=1,column=0,padx=4,pady=4)

        self.label_Age = tk.Label(self.frame,text="Age",font=('Arial',24))
        self.label_Age.grid(row=0,column=1,padx=4,pady=4)
        self.entry_Age = tk.Entry(self.frame,font=('Arial',18),width=14,)
        self.entry_Age.grid(row=1,column=1,padx=4,pady=4)

        self.label_Height = tk.Label(self.frame,text="Height",font=('Arial',24))
        self.label_Height.grid(row=0,column=2,padx=4,pady=4)
        self.entry_Height = tk.Entry(self.frame,font=('Arial',18),width=14,)
        self.entry_Height.grid(row=1,column=2,padx=4,pady=4)

        self.label_Weight = tk.Label(self.frame,text="Weight",font=('Arial',24))
        self.label_Weight.grid(row=0,column=3,padx=4,pady=4)
        self.entry_Weight = tk.Entry(self.frame,font=('Arial',18),width=14,)
        self.entry_Weight.grid(row=1,column=3,padx=4,pady=4)
# frame
        self.frame_btn = tk.Frame(root)
        self.frame_btn.pack()
# Buttons
        self.add_btn = tk.Button(self.frame_btn,text="Add",command=self.add_patient,font=('Arial',15),width=10)
        self.add_btn.grid(row=0,column=0,padx=3,pady=10)

        self.Clear_btn = tk.Button(self.frame_btn,text="Clear",command=self.clear,font=('Arial',15),width=10)
        self.Clear_btn.grid(row=0,column=1,padx=3,pady=10)

        self.Exit_btn = tk.Button(self.frame_btn,text="Exit",command=self.exit,font=('Arial',15),width=10)
        self.Exit_btn.grid(row=0,column=2,padx=3,pady=10)

        self.Save_btn = tk.Button(self.frame_btn,text="Save",command=self.save,font=('Arial',15),width=10)
        self.Save_btn.grid(row=1,column=0,padx=3,pady=10)

        self.load_btn = tk.Button(self.frame_btn,text="Load",command=self.load,font=('Arial',15),width=10)
        self.load_btn.grid(row=1,column=1,padx=3,pady=10)

        self.Show_btn = tk.Button(self.frame_btn,text="Show",command=self.show,font=('Arial',15),width=10)
        self.Show_btn.grid(row=1,column=2,padx=3,pady=10)
# Result
        self.result_label = tk.Label(root,text="",font=('Arial',14),fg='blue')
        self.result_label.pack(padx=4,pady=4)
        
    def classify_age(self,age):
        if age < 18:
            return "Child"
        elif age < 60:
          return "Adult"
        else:
          return "Senior"
        
    def heart_risk(self, age, bmi):
        if age > 50 and bmi > 30:
            return "High"
        elif age > 30 and bmi > 25:
            return "Moderate"
        else:
            return "Low"

    def add_patient(self):
        try:
         name = self.entry_Name.get().strip()
         age = int(self.entry_Age.get().strip())
         height = float(self.entry_Height.get().strip())
         weight = float(self.entry_Weight.get().strip())
         bmi = round(weight/(height**2),2)

         age_group = self.classify_age(age)
         risk = self.heart_risk(age,bmi)
         
         self.data_patient[name]={
            'Age': age,
            'Height': height,
            'Weight' : weight,
            'BMI'  : bmi,
            'Age Group' : age_group,
            'Heart Risk': risk
        }
         self.result_label.config(text=f'{name} added. BMI: {bmi}, Group: {age_group}, Risk: {risk}')
         self.clear_inputs()
        except Exception as e:
           self.result_label.config(text=f"Error: {str(e)}")
    
    def show(self):
     if not self.data_patient:
        self.result_label.config(text="No data to show.")
        return
     summary = "\n".join([f"{k}: BMI={v['BMI']}, Group={v['Age Group']}, Risk={v['Heart Risk']}"
                           for k,v in self.data_patient.items()])
     self.result_label.config(text=summary)

    def clear_inputs(self):
        self.entry_Name.delete(0, tk.END)
        self.entry_Age.delete(0, tk.END)
        self.entry_Height.delete(0, tk.END)
        self.entry_Weight.delete(0, tk.END)

    def clear(self):
        self.clear_inputs()
        self.result_label.config(text='')

    def exit(self):
        self.root.destroy()

    def save(self):
        file_path = filedialog.asksaveasfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv'),('JSON Files','.json')])
        try:
         if file_path.endswith('.csv'):
            with open (file_path,'w',newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Name','Age','Height','Weight','BMI','Age Group','Heart Risk'])
                for name,data in self.data_patient.items():
                   writer.writerow([name,data['Age'],data['Height'],data['Weight'],data['BMI'],data['Age Group'],data['Heart Risk']])

         elif file_path.endswith('.json'):
             with open (file_path,'w') as file:
                 json.dump(self.data_patient,file,indent=4)
         self.result_label.config(text="Data saved successfully.")
        except Exception as e:
            self.result_label.config(text=f"Save error: {str(e)}")

    def load (self):
        file_path = filedialog.askopenfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv'),('JSON Files','*.json')])
        try:
         if file_path.endswith('.csv'):
           with open(file_path,'r') as file:
              reader = csv.reader(file)
              next(reader)
              for row in reader:
                 name,age,height,weight,bmi,group,risk = row
                 self.data_patient[name] ={
                    "Age" : int(age),
                    "Height": float(height),
                    "Weight": float(weight),
                    "BMI": float(bmi),
                    "Age Group": group,
                    "Heart Risk": risk

                    }
         elif file_path.endswith('.json'):
           with open (file_path,"r") as file:
              self.data_patient = json.load(file)
         self.result_label.config(text="Data loaded successfully.")
        except Exception as e:
            self.result_label.config(text=f"Load error: {str(e)}")

root = tk.Tk()
app = Health(root)
root.mainloop()