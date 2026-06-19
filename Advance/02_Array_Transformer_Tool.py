import tkinter as tk
import numpy as np
import ast
from tkinter import messagebox

class Array_tool:
    def __init__(self,root):
        self.root = root
        self.root.title('Array Transformer Tool')
        self.root.geometry('600x600')
        self.user = tk.IntVar()
# For top label and Entry 
        self.label_header = tk.Label(root,text=' Enter 2D Array ',font=('Arial',14))
        self.label_header.pack(pady=3)
        self.entry_header = tk.Entry(root,font=('Arial',25),width=30)
        self.entry_header.pack(ipadx=10,ipady=15,pady=5)

# Now for radiobutton
        self.label_radio = tk.Label(root,text='Choose Transformation: ',font=('Arial',14))
        self.label_radio.pack(pady=3)
        self.radio_name = ['Reshape', 'Rotate 90°', 'Flip Left-Right', 'Flip Up-Down', 'Flatten']
        for i,name in enumerate (self.radio_name):
            rb = tk.Radiobutton(root,text=name,variable=self.user,value=i,font=('Arial',12))
            rb.pack(anchor='w',padx=10,pady=8)
# Frame for button
        self.frame = tk.Frame(self.root)
        self.frame.pack()
# Buttons 
        self.apply_btn = tk.Button(self.frame,text="Apply",font=('Arial',14),width=12,command=self.apply)
        self.apply_btn.grid(row=0,column=0,pady=5)
        self.clear_btn = tk.Button(self.frame,text="Clear",font=('Arial',14),width=12,command=self.clear)
        self.clear_btn.grid(row=0,column=1,pady=5)
        self.exit_btn = tk.Button(self.frame,text="Exit",font=('Arial',14),width=12,command=self.exit)
        self.exit_btn.grid(row=0,column=2,pady=5)
# Result _ Labels
        self.label_before = tk.Label(root, text="Original Array:", font=("Arial", 12))
        self.label_before.pack()
        self.text_before = tk.Label(root, text="", font=("Arial", 12), fg="blue")
        self.text_before.pack()

        self.label_after = tk.Label(root, text="Transformed Array:", font=("Arial", 12))
        self.label_after.pack()
        self.text_after = tk.Label(root,text='',font=("Arial", 12), fg="#00FF00")
        self.text_after.pack()

# Functions
    def parse_input(self):
        try:
            text = self.entry_header.get()
            data = ast.literal_eval(text)
            arr = np.array(data)
            return arr
        except Exception as e:
            messagebox.showerror("Input Error", f"Invalid array format:\n{e}")
            return None
        
    def apply(self):
        arr = self.parse_input()
        if arr is None:
            return
        
        self.text_before.config(text=str(arr))
        try:
            choice = self.user.get()
            if choice == 0:
                result = arr.reshape(1,-1)# to Convernt any array (2, arr.size // 2)
            elif choice == 1:
                result = np.rot90(arr)
            elif choice == 2:
                result = np.fliplr(arr)
            elif choice == 3:
                result = np.flipud(arr)
            elif choice == 4:
                result = arr.flatten()
            else:
                raise ValueError("Invalid choice")
            self.text_after.config(text=str(result))
        except Exception as e:
            messagebox.showerror("Error", f"Transformation failed:\n{e}")

    def clear(self):
        self.entry_header.delete(0,tk.END)
        self.text_before.config(text='')
        self.text_after.config(text='')
        self.user.set(-1)
    def exit(self):
        self.root.destroy()

root = tk.Tk()
app = Array_tool(root)
root.mainloop()