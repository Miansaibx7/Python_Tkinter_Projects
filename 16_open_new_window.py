from tkinter import *

def Create_Window():
   # new_window = Toplevel() # Toplevel() = new window 'on top' of other window. linked to a 'bottom' window
     
     new_window = Tk()   # Tk() = new independent window
     new_window.geometry('420x420')
     
     old_window.destroy()     # Close out of old_window

old_window = Tk()
old_window.geometry('420x420')

button = Button(old_window,text='Create new window',command=Create_Window).pack()





old_window.mainloop()