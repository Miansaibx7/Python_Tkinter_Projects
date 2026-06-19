import tkinter as tk
from tkinter import filedialog
import numpy as np
import csv
import json

class Functions:
    def avg(self,data): return np.mean(data)
    def high(self,data): return np.max(data)
    def low(self,data): return np.min(data)

class Login:
    def __init__(self,root):
        self.root = root
        self.root.geometry("500x500")
        self.root.title("Login Sytem with Score Summary")
        self.current_user = None
        self.func = Functions()

# Frame for label and Entry:
        self.frame = tk.Frame(root)
        self.frame.pack()

# Label and Entry:
        self.label_user = tk.Label(self.frame,text="username:",font=('Arial',11,'bold'),width=8)
        self.label_user.grid(row=0,column=0)
        self.entry_user = tk.Entry(self.frame,font=('Arial',12),width=18,justify='left',relief="sunken")
        self.entry_user.grid(row=0,column=1,padx=5,pady=5)
        self.label_password = tk.Label(self.frame,text="password:",font=('Arial',11,'bold'),width=8)
        self.label_password.grid(row=1,column=0)
        self.entry_password = tk.Entry(self.frame,font=('Arial',12),width=18,justify='left',relief="sunken")
        self.entry_password.grid(row=1,column=1,padx=5,pady=5)

        self.result_label = tk.Label(root,text="",font=('Arial',11),fg='blue')
        self.result_label.pack(padx=4,pady=4)
# button frame:
        self.frame_ = tk.Frame(self.root)
        self.frame_.pack()
# Button
        self.button_login = tk.Button(self.frame_,text="Login",width=9,font=('Arial',9),command=self.login)
        self.button_login.grid(row=0,column=1,padx=5,pady=5)
        self.button_register = tk.Button(self.frame_,text="Register",width=9,font=('Arial',9),command=self.register)
        self.button_register.grid(row=0,column=2,padx=5,pady=5)
# Score Entry
        self.score_entry = tk.Entry(root, font=('Arial', 12))
        self.score_entry.pack(pady=5)
        tk.Button(root, text="Add Score", command=self.add_score).pack()

# Save/Load Buttons
        self.frame_io = tk.Frame(root)
        self.frame_io.pack(pady=5)
        tk.Button(self.frame_io, text="Save Backup", command=self.save).grid(row=0, column=0, padx=5)
        tk.Button(self.frame_io, text="Load Backup", command=self.load).grid(row=0, column=1, padx=5)

    def login(self):
        username = self.entry_user.get().strip()
        password = self.entry_password.get().strip()
        try:
            with open('user.json','r') as file:
                users = json.load(file)
        except FileNotFoundError:
            self.result_label.config(text="No users found.")
            return
        
        if username in users and users[username]['password']== password:
            self.current_user = username
            self.result_label.config(text=f"Welcome, {username}!")
            self.show_stats()
        else:
            self.result_label.config(text="Invalid credentials.")


    def register(self):
        username = self.entry_user.get().strip()
        password = self.entry_password.get().strip()
        
        if not username or not password:
            self.result_label.config(text="Both fields required.")
        try:
            with open('user.json',"r") as file:
                users = json.load(file)
        except FileNotFoundError:
            users = {}

        if username in users:
            self.result_label.config('User already exists.')
        else:
            users[username] = {"Password":password,"Scores":[]}
            with open("user.json",'w') as file:
                json.dump(users,file,indent=4)
            self.result_label.config(text='User registered successfully.')

    def add_score(self):
        pass

    def save(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[('CSV File','*.csv'),('JSON File','*.json')])
        if file_path.endswith('.csv'):
            with open (file_path,'w',newline='') as file:
                writer = csv.writer(file)

    def load(self):
        file_path = filedialog.askopenfilename(defaultextension=".csv",filetypes=[('CSV File','*.csv'),('JSON File','*.json')])
        if file_path.endswith('.csv'):
            with open(file_path,'r') as file:
                reader = csv.reader(file)    

root = tk.Tk()
app = Login(root)
root.mainloop()