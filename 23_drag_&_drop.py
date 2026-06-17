from tkinter import *

def drag_start(event):
    widget = event.widget      # After this chnage the label with widget
    widget.startX = event.x
    widget.startY = event.y

def drag_motion(event):
    widget = event.widget        # In every function add this line
    x = widget.winfo_x() - widget.startX + event.x
    y = widget.winfo_y() - widget.startY + event.y
    widget.place(x=x,y=y)

# One another method which is so easy add a line of code in the first line

# def drag_start1(event):
#     label2.startX = event.x
#     label2.startY = event.y

# def drag_motion1(event):
#     x = label2.winfo_x() - label2.startX + event.x
#     y = label2.winfo_y() - label2.startY + event.y
#     label2.place(x=x,y=y)

window = Tk()
window.geometry('420x420')

label = Label(window,bg='red',width=10,height=5)
label.place(x=0,y=0)

label2 = Label(window,bg='blue',width=10,height=5)
label2.place(x=100,y=100)

label.bind('<Button-1>',drag_start)
label.bind('<B1-Motion>',drag_motion)

label2.bind('<Button-1>',drag_start)
label2.bind('<B1-Motion>',drag_motion)


window.mainloop()