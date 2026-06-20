import tkinter as tk
import numpy as np

class Functions:
    def Circle_Area(self,radius): return np.pi * radius**2
    def Circle_Perimeter(self,radius): return 2 * np.pi * radius

    def rectangle_area(self,length,width): return np.multiply(length, width)
    def rectangle_Perimeter(self,lenght,width): return 2 * np.add(lenght,width)

    def triangle_area(self,base,height):return 0.5 * np.multiply(base, height)
    def triangle_perimeter(self,a, b, c):return a + b + c

root = tk.Tk()

class Geometry:
    def __init__(self,root):
        self.root = root
        self.func = Functions()
        self.expression = ""
        self.root.title("Geometry Calculator")
        self.root.geometry("600x700")

# Label and Entry For Circle:
        self.label_circle = tk.Label(root,text="Circle",font=('Arial',20))
        self.label_circle.pack()
        self.entry_circle = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_circle.pack(padx=5)
# Button circle
        self.button_circle = tk.Button(root,text="Calculate Circle",width=15,command=self.circle)
        self.button_circle.pack(pady=5)
        
# Label and Entry For Rectangle:
        self.label_rectangle = tk.Label(root,text="Rectangle",font=('Arial',20))
        self.label_rectangle.pack()
        self.entry_rect_len = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_rect_len.pack(padx=5)
        self.entry_rect_wid = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_rect_wid.pack(padx=5)
# Button rectangle
        self.button_rectangle = tk.Button(root,text="Calculate Rectangle",width=15,command=self.rectangle)
        self.button_rectangle.pack(pady=5)
        
# Label and Entry For triangle:
        self.label_triangle = tk.Label(root,text="Area of Triangle",font=('Arial',20))
        self.label_triangle.pack()
        self.entry_tri_base = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_tri_base.pack(padx=5)
        self.entry_tri_height = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_tri_height.pack(padx=5)
# Button triangle:
        self.button_triangle = tk.Button(root,text="Calculate Area",width=15,command=self.triangle_area)
        self.button_triangle.pack(pady=5)

# Perimeter of Triangle
        self.label_perimeter = tk.Label(root,text="Perimeter of Triangle",font=('Arial',20))
        self.label_perimeter.pack()
        self.entry_tri_a = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_tri_a.pack(padx=5)
        self.entry_tri_b = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_tri_b.pack(padx=5)
        self.entry_tri_c = tk.Entry(root,width=12,font=('Arial',15),justify="left",relief="ridge",borderwidth=3)
        self.entry_tri_c.pack(padx=5)
# Button triangle:
        self.button_triangle = tk.Button(root,text="Calculate Perimeter",width=15,command=self.triangle_per)
        self.button_triangle.pack(pady=5)

 # ===== Result Display :
        self.result_label = tk.Label(root, text="", font=('Arial', 14), fg="blue")
        self.result_label.pack(pady=10)

    def circle(self):
        try:
            r = float(self.entry_circle.get())
            area = self.func.Circle_Area(r)
            perimeter = self.func.Circle_Perimeter(r)
            self.result_label.config(text=f"Circle:\n Area:{area:.2f}\n Perimeter:{perimeter:.2f}\n")
        except:
            self.result_label.config(text="Invalid input for circle")
    def rectangle(self):
        try:
         l = float(self.entry_rect_len.get())
         w = float(self.entry_rect_wid.get())
         area = self.func.rectangle_area(l,w)
         perimeter = self.func.rectangle_Perimeter(l,w)
         self.result_label.config(text=f"Rectangle:\n Area:{area:.2f}\n Perimeter:{perimeter:.2f}\n")
        except:
            self.result_label.config(text="Invalid input for rectangle")

    def triangle_area(self):
        try:
         base = float(self.entry_tri_base.get())
         height = float(self.entry_tri_height.get())
         area = self.func.triangle_area(base,height)
         self.result_label.config(text=f"Triangle:\n Area:{area:.2f}\n")
        except:
            self.result_label.config(text="Invalid input for triangle area")
    def triangle_per(self):
        try:
            a = float(self.entry_tri_a.get())
            b = float(self.entry_tri_b.get())
            c = float(self.entry_tri_c.get())
            perimeter = self.func.triangle_perimeter(a,b,c)
            self.result_label.config(text=f"Triangle:\n Perimeter:{perimeter}\n")
        except:
            self.result_label.config(text="Invalid input for triangle Perimeter")

app = Geometry(root)
root.mainloop()