import tkinter as tk
from tkinter import messagebox,filedialog
import numpy as np
import json
import os

root = tk.Tk()

class Inventory:
    def __init__(self,root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("600x600")
        self.inventory = []

# Label
        self.label_title = tk.Label(root, text="Inventory System", font=("Arial", 18, "bold"))
        self.label_title.pack(pady=10)
# Label Name:
        self.name_label = tk.Label(root,text="Item Name",font=("Arial",11))
        self.name_label.pack(pady=10)
        # Entry name:
        self.name_entry = tk.Entry(root ,font=('Arial', 8), justify='left', relief="sunken")
        self.name_entry.pack()

# Label stock:
        self.stock_label = tk.Label(root,text="Stock Quantity",font=("Arial",11))
        self.stock_label.pack(pady=10)
        # Entry name:
        self.stock_entry = tk.Entry(root ,font=('Arial', 8), justify='left', relief="sunken")
        self.stock_entry.pack()

# Label price:
        self.price_label = tk.Label(root,text="Price per Unit",font=("Arial",11))
        self.price_label.pack(pady=10)
        # Entry price:
        self.price_entry = tk.Entry(root , font=('Arial', 8), justify='left', relief="sunken")
        self.price_entry.pack()

# Label price:
        self.sales_label = tk.Label(root,text="Units Sold ",font=("Arial",11))
        self.sales_label.pack(pady=10)
        # Entry price:
        self.sales_entry = tk.Entry(root ,font=('Arial', 8), justify='left', relief="sunken")
        self.sales_entry.pack()
# Frame
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=10)
# Buttons
        self.addbtn = tk.Button(self.btn_frame,text="Add Item",font=("Arial",14),command=self.add_item,width=11,)
        self.addbtn.grid(row=0,column=0,padx=5,pady=4)

        self.removebtn = tk.Button(self.btn_frame,text="Remove Item",font=("Arial",14),command=self.remove_item,width=11,)
        self.removebtn.grid(row=0,column=1,padx=5,pady=4)

        self.viewbtn = tk.Button(self.btn_frame,text="View Report",font=("Arial",14),command=self.show_report,width=11,)
        self.viewbtn.grid(row=1,column=0,padx=5,pady=4)

        self.savebtn = tk.Button(self.btn_frame,text="Save to File",font=("Arial",14),command=self.Save_file,width=11,)
        self.savebtn.grid(row=1,column=1,padx=5,pady=4)

        self.loadbtn = tk.Button(self.btn_frame,text="Load from File",font=("Arial",14),command=self.Load_file,width=11,)
        self.loadbtn.grid(row=2,column=0,columnspan=2,padx=5,pady=4)

        self.report_text = tk.Text(self.root, height=10, width=60)
        self.report_text.pack(pady=10)
        
# Add items function
    def add_item(self):
     try:
        name = self.name_entry.get()
        stock = int(self.stock_entry.get())
        price = float(self.price_entry.get())
        sales = int(self.sales_entry.get())
        self.inventory.append({
            "Name" : name,
            "Stock" : stock,
            "Price" : price,
            "Sales" : sales
        })
        messagebox.showinfo("Success", f"{name} added to inventory successfully.")

# Clear entry fields after successful addition
        self.name_entry.delete(0, tk.END)
        self.stock_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.sales_entry.delete(0, tk.END)
     except ValueError:
        messagebox.showerror("Error", "Invalid input. Please enter correct data types.")

# Remove items function
    def remove_item(self):
       name = self.name_entry.get().strip().lower()
       original_length = len(self.inventory)
       self.inventory =[item for item in self.inventory if item ["Name"]!=name]
       if len(self.inventory) < original_length:
          messagebox.showinfo("Removed", f"{name} was removed from the inventory.")
       else:
          messagebox.showerror("Not Found", f"{name} Not found in the inventory.")
          self.name_entry.delete(0, tk.END)

# View Report function  
    def show_report(self):
       if not self.inventory:
          messagebox.showinfo("No Data","No inventory data available.")
          return
       
       stock_arr = np.array([item["Stock"]for item in self.inventory])
       price_arr = np.array([item["Price"]for item in self.inventory])
       sales_arr = np.array([item["Sales"]for item in self.inventory])

       revenue = np.sum(price_arr * sales_arr)
       total_stock = np.sum(stock_arr)

       report = f"Total items: {len(self.inventory)}\n"
       report += f"Total Revenue:${revenue:.2f}\n"
       report += f"Total Stock Remaining: {total_stock} units\n\n"

       report += 'Items:\n'
       for item in self.inventory:
          report += f"{item['Name']} - Stock: {item['Stock']}, Sold: {item['Sales']}, Price: ${item['Price']}\n"

# This Section used for text
       self.report_text.delete('1.0',tk.END)
       self.report_text.insert(tk.END,report)

# Save Function:
    def Save_file(self):
       file_path = filedialog.asksaveasfilename(defaultextension=".json")
       if file_path:
          with open (file_path,'w') as file:
             json.dump(self.inventory,file)
             messagebox.showinfo("Saved", "Inventory saved successfully.")
# Load Function:
    def Load_file(self):
          file_path = filedialog.askopenfilename(filetypes=[('JSON files','*.json')])
          if file_path and os.path.exists(file_path):
             with open (file_path,'r') as file:
                self.inventory = json.load(file)
                messagebox.showinfo("Loaded", "Inventory loaded successfully.")
          else:
            messagebox.showerror("Error", "File not found.")

if __name__ == "__main__":
    app = Inventory(root)
    root.mainloop()