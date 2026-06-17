from tkinter import *

def Something(event):
    # print(f"You press a key: {event.keysym}")
    label.config(text=event.keysym)

window = Tk()

# window.bind(event,function) takes two thing argurments event and function
# event what you want to set and fuction the work of evet
window.bind("<Key>",Something)

label = Label(window,font=('Helvetica',50))
label.pack()

window.mainloop()