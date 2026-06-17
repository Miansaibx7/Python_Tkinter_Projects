from tkinter import *

def display():
    if (x.get()==1)& (y.get()==0):
        print("I like Python...")
    elif (x.get()==0)& (y.get()==1):
        print("I like java")
    elif (x.get()==1)& (y.get()==1):
        print("I like both python & java")
    else:
        print("I don't like either...")

window = Tk()

x = IntVar()
checkbox = Checkbutton(window,text="Python",variable=x,offvalue=0,onvalue=1,command=display)
checkbox.config(font=('Arial',20)) # change the font
checkbox.config(fg="#0000FF")    
checkbox.config(activeforeground="#0000FF")
checkbox.config(bg="#000000")
checkbox.config(activebackground="#000000")
photo = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\image.png",)
checkbox.config(image=photo,compound='left')
checkbox.config(padx=20,pady=50,width=320,height=60) # padx and y are used for text move
checkbox.config(anchor='w')
checkbox.pack()

y = IntVar()
checkbox2 = Checkbutton(window,text="Java",variable=y,offvalue=0,onvalue=1,command=display)
checkbox2.config(font=('Arial',20)) # change the font
checkbox2.config(fg="#0000FF")    
checkbox2.config(activeforeground="#0000FF")
checkbox2.config(bg="#000000")
checkbox2.config(activebackground="#000000")
photo2 = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\image2.png",)
checkbox2.config(image=photo2,compound='left')
checkbox2.config(padx=20,pady=50,width=320,height=80) # padx and y are used for text move
checkbox2.config(anchor='w')
checkbox2.pack()






window.mainloop()