from tkinter import *

#grid() = geometry manager that organizes widgets in a table-like structure in a parent

window = Tk()

titlelabel = Label(window,text="Enter your info",font=('Arial',20)).grid(row=0,column=0,columnspan=3)
                     # the size of column depends upon label width
namelabel = Label(window,text="First Name",width=15,bg='red').grid(row=1,column=0)
nameentry = Entry(window).grid(row=1,column=1)

lastnamelabel = Label(window,text='Last Name',bg='green').grid(row=2,column=0)
lastnameentry = Entry(window).grid(row=2,column=1)

emaillabel = Label(window,text="Email",width=20,bg='blue').grid(row=3,column=0)
emailentry = Entry(window).grid(row=3,column=1)

submitbutton = Button(window,text='Submit',).grid(row=4,column=0,columnspan=3) # columnspan = to change in only column




window.mainloop()