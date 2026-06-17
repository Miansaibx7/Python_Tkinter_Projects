from tkinter import *

# def move_up(event): # add some new codanites
#     label.place(x=label.winfo_x(),y=label.winfo_y()-10) # the -10 is the speed up of the image

# def move_down(event): 
#     label.place(x=label.winfo_x(),y=label.winfo_y()+10) 

# def move_left(event): 
#     label.place(x=label.winfo_x()-10,y=label.winfo_y()) 

# def move_right(event): 
#     label.place(x=label.winfo_x()+10,y=label.winfo_y())

window = Tk()
# window.geometry('500x500')

# window.bind("<w>",move_up)
# window.bind("<s>",move_down)
# window.bind("<a>",move_left)
# window.bind("<d>",move_right)
# window.bind("<Up>",move_up)
# window.bind("<Down>",move_down)
# window.bind("<Left>",move_left)
# window.bind("<Right>",move_right)

# myimage = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\images.png")
# label = Label(window,image=myimage,bg='red')
# label.place(x=0,y=0)

#-------------------------------------------------------------------------------------------
# for image MOVES
def move_up(event):
    canvas.move(myimage,0,-10)
def move_down(event):
    canvas.move(myimage,0,10)
def move_left(event):
    canvas.move(myimage,-10,0)
def move_right(event):
    canvas.move(myimage,10,0)

window.bind('<w>',move_up)
window.bind('<s>',move_down)
window.bind('<a>',move_left)
window.bind('<d>',move_right)
window.bind("<Up>",move_up)
window.bind("<Down>",move_down)
window.bind("<Left>",move_left)
window.bind("<Right>",move_right)

canvas = Canvas(window,width=500,height=500)
canvas.pack()

photoimage = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\images.png")
myimage = canvas.create_image(0, 0, image=photoimage, anchor=NW)

window.mainloop()

