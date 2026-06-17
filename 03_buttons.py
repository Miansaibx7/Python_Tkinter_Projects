from tkinter import *

# button = you click it, then it does stuff

window = Tk()

count = 0
def Click():          # function used for command option
    global count
    count += 1
    print(f"{count}:You click a button")

photo = PhotoImage(file='pic.png')

button = Button(window,
                text="Click Me",
                command=Click,       # for command first define a function
                font=("Comic sans",30),
                fg="#00FF00",
                background='black',
                activeforeground="#00FF00",
                activebackground='black',
                image=photo,
                compound='bottom'
                ).pack()







window.mainloop()