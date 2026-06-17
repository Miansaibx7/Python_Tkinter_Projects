from tkinter import *

# widgets = GUI element, buttons,textboxes,labels,images
# windows = serves as a container to hold or contain these widgets

window = Tk() #instantiate an instance of a window
window.geometry("420x420")
window.title("GUI Program")

icon = PhotoImage(file="pic.png") # used for upload image in title
window.iconphoto(True,icon)

window.config(background="purple") # used for color


window.mainloop() #place window on computer screen, listen for events