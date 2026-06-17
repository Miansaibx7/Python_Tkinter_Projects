from tkinter import *

def Dosomething(event):
    print(F"You press a mouse button: {event.x},{event.y}")

window = Tk()

# window.bind("<Button-1>",Dosomething) # left mouse click
# window.bind("<Button-2>",Dosomething) # scroll wheel mouse click
# window.bind("<Button-3>",Dosomething) # right mouse click
# window.bind("<ButtonRelease>",Dosomething) 
# window.bind("<Enter>",Dosomething) # enter the window
# window.bind("<Leave>",Dosomething) # leave the window
window.bind("<Motion>",Dosomething) # where the mouse moved


window.mainloop()