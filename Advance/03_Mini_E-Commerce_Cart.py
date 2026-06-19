import tkinter as tk
import numpy as np

class Mini:
    def __init__(self,root):
        self.root = root
        self.root.title('Mini E-Commerce Cart')
        self.root.geometry('500x500')
        self.add_items = []

    # frame for Entry:
        self.frame = tk.Frame(self.root)
        self.frame.pack()
    # Label and Entry:
        self.label_q = tk.Label(self.frame,text='Quantity',font=('Arial',18))
        self.label_q.grid(row=0,column=0)
        self.entry_q = tk.Entry(self.frame,font=('Arial',18),width=18)
        self.entry_q.grid(row=1,column=0,pady=3,padx=4)

        self.label_pric = tk.Label(self.frame,text='Price',font=('Arial',18))
        self.label_pric.grid(row=0,column=1)
        self.entry_pric = tk.Entry(self.frame,font=('Arial',18),width=18)
        self.entry_pric.grid(row=1,column=1,pady=3,padx=4)
# Frame for button
        self.frame_btn = tk.Frame(self.root)
        self.frame_btn.pack()
# Buttons
        self.add_btn = tk.Button(self.frame_btn,text="Add Item",font=('Arial',12),width=10,command=self.add)
        self.add_btn.grid(row=0,column=0,pady=10,padx=4)

        self.remove_btn = tk.Button(self.frame_btn,text="Remove Item",font=('Arial',12),width=10,command=self.remove)
        self.remove_btn.grid(row=0,column=1,pady=10,padx=4)

        self.clear_btn = tk.Button(self.frame_btn,text="Clear",font=('Arial',12),width=10,command=self.clear)
        self.clear_btn.grid(row=1,column=0,pady=10,padx=4)

        self.exit_btn = tk.Button(self.frame_btn,text="Exit",font=('Arial',12),width=10,command=self.exit)
        self.exit_btn.grid(row=1,column=1,pady=10,padx=4)

        self.result_label = tk.Label(root,text='',font=('Arial',16),fg='blue')
        self.result_label.pack()

    def add(self):
        try:
            q = int(self.entry_q.get())
            p = float(self.entry_pric.get())
            self.add_items.append((q,p))
            self.update_summary()
            self.entry_q.delete(0, tk.END)
            self.entry_pric.delete(0, tk.END)

        except:
            self.result_label.config(text="Enter valid numbers!", fg='red')


    def remove(self):
        if self.add_items:
            self.add_items.pop()
            self.update_summary()
        else:
            self.result_label.config(text="Cart is already empty!", fg='red')


    def clear(self):
        self.add_items.clear()
        self.entry_q.delete(0, tk.END)
        self.entry_pric.delete(0, tk.END)
        self.result_label.config(text="Cart cleared.", fg='green')


    def exit(self):
        self.root.destroy()

    def update_summary(self):
        data = np.array(self.add_items)
        if data.size == 0:
         self.result_label.config(text="Cart is empty", fg='gray')
         return
    
        quantities = data[:,0]
        prices = data[:,1]
        total = np.sum(quantities*prices)

        # Discount
        discount = 0.1 if total > 100 else 0
        discount_total = total *(1-discount)

        msg = f'Items:{len(self.add_items)}\n Total:${total:.2f}'

        if discount > 0:
            msg += f'\n 10% Discount Applied\nFinal: ${discount_total:.2f}'

        self.result_label.config(text=msg, fg='blue') 

root = tk.Tk()
app = Mini(root)
root.mainloop()