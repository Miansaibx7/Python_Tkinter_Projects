from tkinter import *

# Label = an area widget that holds text and/or an image within a window

window = Tk()
window.geometry('420x420')
photo = PhotoImage(file="pic.png")

label = Label(window,                   # widget
              text="Hello world",       # text
              font=("Arial",20,'bold'), # style,size,degsin
              fg="green",               # text color
              bg="black",               # background color of text
              relief= "flat",           # use for broder
              bd= 20,                   # use for broder size
              padx=20,                  # move text left to right
              image=photo,              # use for image
              compound="bottom"         # use for direction
              ).pack()                  # show



window.mainloop()