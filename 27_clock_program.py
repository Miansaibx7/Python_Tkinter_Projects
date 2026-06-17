from tkinter import *
from time import *

def update():
    time_string = strftime('%I:%M:%S %p') # %p is used for am and pm
    time_label.config(text=time_string)
    # Set for day
    day_sting = strftime("%A")
    day_label.config(text=day_sting)
    # Set for date
    date_string = strftime('%B %d-%Y')
    date_label.config(text=date_string)

    window.after(1000, update)  # Schedule update again after 1 second


window = Tk()
window.geometry('500x500')
# label set for time
time_label = Label(window,font=("Arial",50),fg="#00FF00",bg="black")
time_label.pack()
# label set for day
day_label = Label(window,font=("Ink Free",25))
day_label.pack()
# label set for date
date_label = Label(window,font=("Ink Free",25))
date_label.pack()

update()  # lets define a function

window.mainloop()