from tkinter import *
from tkinter import colorchooser

def click():
    # color = colorchooser.askcolor()
    # print(color)
    # colorhex = color[1]   # choice the color see in result [1]
    # window.config(bg=colorhex) # change a background color

# let more short the code
  color = colorchooser.askcolor()
  colorhex = color[1]   # choice the color see in result [1]
  window.config(bg=colorhex)

#  let more short the code
#   color = colorchooser.askcolor()   
#   window.config(bg=color[1])

#  let more short the code
#   window.config(bg=colorchooser.askcolor()[1])




window = Tk()
window.geometry('420x420')

button = Button(window,text="Click",command=click).pack()




window.mainloop()