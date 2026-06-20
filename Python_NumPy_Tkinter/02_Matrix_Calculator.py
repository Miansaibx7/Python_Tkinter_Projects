import tkinter as tk
import numpy as np

class Function:
    def add(self,a,b): return np.add(a,b)
    def subtract(self,a,b): return np.subtract(a,b)
    def mult(self,a,b): return np.matmul(a,b)

root = tk.Tk()
class Matrix:
    def __init__(self,root):
        self.root = root
        self.func = Function()
        self.root.title("Matrix Calculator")
        self.root.geometry('600x600')

# Label__1
        self.matrixone = tk.Label(root,text="Enter First Matrix",font=("Arial",18))
        self.matrixone.pack()
        self.matrix1 = tk.Text(root,height=5, width=30,font=("Arial",20))
        self.matrix1.pack()
# Label__2
        self.matrixtwo = tk.Label(root,text="Enter Second Matrix",font=("Arial",18))
        self.matrixtwo.pack(padx=8,pady=10)
        self.matrix2 = tk.Text(root,height=5, width=30,font=("Arial",20))
        self.matrix2.pack(padx=8,pady=10)
# Button
        self.btn_addmatrix = tk.Button(root,text="Add Matrix",font=("Arial",10),command=self.add_,width=12)
        self.btn_addmatrix.pack(pady=8)
        self.btn_submatrix = tk.Button(root,text="Subtract Matrix",font=("Arial",10),command=self.sub_,width=12)
        self.btn_submatrix.pack(pady=8)
        self.btn_mulmatrix = tk.Button(root,text="Multiply Matrix",font=("Arial",10),command=self.mul_,width=12)
        self.btn_mulmatrix.pack(pady=8)
# Result label
        self.label_result = tk.Label(self.root,text='',fg="blue",font=("Arial",14))
        self.label_result.pack()

    def get_matrix(self,widget):
        try:
            lines = widget.get("1.0", tk.END).strip().split('\n')
            matrix = np.array([[float(num) for num in line.strip().split()] for line in lines])
            return matrix
        except:
            self.label_result.config(text="Invalid matrix format")
            return None

    def add_(self):
        try:
          num1 = self.get_matrix(self.matrix1)
          num2 = self.get_matrix(self.matrix2)
          result = self.func.add(num1,num2)
          self.label_result.config(text=f"Result:\n{result}")
        except:
             self.label_result.config(text="Matrices must have the same shape")

    def sub_(self):
        try:
          num1 = self.get_matrix(self.matrix1)
          num2 = self.get_matrix(self.matrix2)
          result = self.func.subtract(num1,num2)
          self.label_result.config(text=f"Result:\n{result}")
        except:
             self.label_result.config(text="Matrices must have the same shape")

    def mul_(self):
        try:
          num1 = self.get_matrix(self.matrix1)
          num2 = self.get_matrix(self.matrix2)
          result = self.func.mult(num1,num2)
          self.label_result.config(text=f"Result:\n{result}")
        except:
             self.label_result.config(text="Matrices must have the same shape")




app = Matrix(root)
root.mainloop()
        
