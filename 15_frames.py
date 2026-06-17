
# frame = a rectangular container to group and hold widgets
# from tkinter import *
import tkinter as tk

window = tk.Tk()

window.geometry('420x420')

frame = tk.Frame(window,bg='pink',bd=5,relief='sunken')
# frame.pack(side='bottom') 
frame.place(x=100,y=200)          # can place any where

button = tk.Button(frame,text="W",font=('Consolas',25),width=3).pack(side='top')
button = tk.Button(frame,text="A",font=('Consolas',25),width=3).pack(side='left')
button = tk.Button(frame,text="S",font=('Consolas',25),width=3).pack(side='left')
button = tk.Button(frame,text="D",font=('Consolas',25),width=3).pack(side='left')








window.mainloop()