import numpy as np
import tkinter as tk
from tkinter import filedialog
import csv
import json

class Medical:
    def __init__(self,root):
        self.root = root
        self.root.title("Patient Health Monitor")
        self.root.geometry('700x600')
        self.patients_data = []  # To store submitted data
# Fields for Labels and Entrys
        self.fields = ["Name", "Age", "Gender", "Disease", "Test Result"]
        self.labels = []
        self.entries = []
# Frame
        self.frame = tk.Frame(self.root)
        self.frame.pack(pady=20)
# Labels and Entry Widgets
        ro = 0 
        col = 0
        for i,field in enumerate(self.fields):
            label = tk.Label(self.frame,text=field,font=('Arial',14),width=16,)
            label.grid(row=ro,column=col, pady=5)
            
            entry = tk.Entry(self.frame)
            entry.grid(row=ro+1,column=col,pady=5)

            self.labels.append(label)
            self.entries.append(entry)

            if col == 0:
                col = 1
            else:
                col = 0
                ro += 2
# Butthon frame
        self.btn_frame = tk.Frame(root)
        self.btn_frame.pack()

        self.btn_fields = ["Submit","Save/File","Load/File",'Clear','Exit','Analyze']
        self.btn_command = [self.submit,self.save,self.load,self.clear,self.exit,self.analyze]
        self.btn = []
        row_ = 0
        col_ = 0
        for i in range (len(self.btn_fields)):
            button = tk.Button(self.btn_frame,text=self.btn_fields[i],command=self.btn_command[i],width=10,font=('Arial',16))
            button.grid(row=row_,column=col_,padx=6,pady=8)
            
            self.btn.append(button)
            col_ += 1
            if col_ > 2:
                col_ = 0
                row_ +=1

          # Filter frame
        self.filter_frame = tk.Frame(root)
        self.filter_frame.pack(pady=10)

        tk.Label(self.filter_frame, text="Search by:", font=('Arial', 12)).grid(row=0, column=0, padx=5)
        self.filter_option = tk.StringVar()
        self.filter_option.set("Name")

        self.filter_menu = tk.OptionMenu(self.filter_frame, self.filter_option, "Name", "Disease")
        self.filter_menu.grid(row=0, column=1, padx=5)

        self.filter_entry = tk.Entry(self.filter_frame)
        self.filter_entry.grid(row=0, column=2, padx=5)

        self.filter_btn = tk.Button(self.filter_frame, text="Filter", command=self.filter_data)
        self.filter_btn.grid(row=0, column=3, padx=5)
# Output Text Area
        self.text_result = tk.Text(root, font=('Arial',11), fg='blue', height=10, width=80)
        self.text_result.pack(pady=10)

    def filter_data(self):
       keyword = self.filter_entry.get().strip().lower()
       field = self.filter_option.get()

       if not keyword:
           self.text_result.insert(tk.END, "Please enter a search keyword.\n")
           return

       matches = []
       for patient in self.patients_data:
           value = patient.get(field, '').lower()
           if keyword in value:
               matches.append(patient)

       if matches:
           self.text_result.insert(tk.END, f"\n--- Filtered by {field}: '{keyword}' ---\n")
           for i, patient in enumerate(matches, 1):
               self.text_result.insert(tk.END, f"{i}. {patient}\n")
       else:
           self.text_result.insert(tk.END, f"No records found for {field}: '{keyword}'\n")


    def submit(self):
       try:
        values = [entry.get().strip() for entry in self.entries]
        if all (values):
            data_dict = dict(zip(self.fields,values))
            self.patients_data.append(data_dict)
            self.text_result.insert(tk.END, f"Submitted Data: {values}\n")
            # Clear entries after submission
            for entry in self.entries:
                entry.delete(0, tk.END)
        else:
            self.text_result.insert(tk.END, "Please fill all fields.\n")
       except Exception as e:
         self.text_result.insert(tk.END, f"Error: {str(e)}\n")

    def analyze(self):
        if not self.patients_data:
            self.text_result.insert(tk.END, "No data to analyze.\n")
            return
        try:
            age = np.array([int(p['Age'])for p in self.patients_data])
            test_result = np.array([float(p["Test Result"])for p in self.patients_data])
            diseases = [p['Disease'].strip().lower()for p in self.patients_data]
            disease_name,disease_count = np.unique(diseases,return_counts=True)

            self.text_result.insert(tk.END, "\n--- Analysis Summary ---\n")
            self.text_result.insert(tk.END,f"Total Patients: {len(self.patients_data)}\n")
            self.text_result.insert(tk.END, f"Age → Min: {np.min(age)}, Max: {np.max(age)}, Avg: {np.mean(age):.1f}\n")
            self.text_result.insert(tk.END, f"Test Results → Min: {np.min(test_result)}, Max: {np.max(test_result)}, Avg: {np.mean(test_result):.1f}\n")
            self.text_result.insert(tk.END, "Disease Frequency:\n")
            for name,count in zip(disease_name,disease_count):
                self.text_result.insert(tk.END, f"  {name}: {count}\n")
            self.text_result.insert(tk.END, "------------------------\n")
        except Exception as e:
            self.text_result.insert(tk.END, f"Analysis Error: {str(e)}\n")

       

    def save(self):
        data = [entry.get().strip()for entry in self.entries]
        file_path = filedialog.asksaveasfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv'),('JSON Files','*.json')])
        try:
         if file_path.endswith('.csv'):
            with open(file_path,'w',newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Name','Age','Gender','Disease','Test Result'])
                writer.writerow(data)
         elif file_path.endswith('.json'):
            with open(file_path,'w') as file:
                 json.dump(self.patients_data,file,indent=4)
            self.text_result.insert(tk.END, "File has been saved.\n")
        except Exception as e:
            self.text_result.insert(tk.END, f"Error: {str(e)}\n")

    def load(self):
        file_path = filedialog.askopenfilename(defaultextension='.csv',filetypes=[('CSV Files','*.csv'),('JSON Files','*.json')])
        try:
            if file_path.endswith('.csv'):
                with open (file_path,'r') as file:
                    reader = csv.reader(file)
                    header = next(reader)
                    values = next(reader)
                    for i in range(len(self.entries)):
                        self.entries[i].delete(0,tk.END)
                        self.entries[i].insert(0,values[i])
            elif file_path.endswith('.json'):
                with open(file_path,'r') as file:
                    data = json.load(file)
                    if isinstance(data, list) and data:
                      first_entry = data[0]
                      for i, field in enumerate(self.fields):
                       self.entries[i].delete(0, tk.END)
                       self.entries[i].insert(0, first_entry.get(field, ""))
                      self.text_result.insert(tk.END, "File loaded successfully.\n")
        except Exception as e:
            self.text_result.insert(tk.END, f"Load Error: {str(e)}\n")

    def clear(self):
        for entry in self.entries:
         entry.delete(0,tk.END)
        self.text_result.delete(1.0, tk.END)

    def exit(self):
        self.root.destroy()

root = tk.Tk()
APP = Medical(root)
root.mainloop()