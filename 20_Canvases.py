from tkinter import *

# canvas = widget that is used to draw graps, plots, images in a window

window = Tk()

canvas = Canvas(window,height=500,width=500)
#canvas.create_line(0,0,500,500,fill='blue',width=5)
                 #(x,ystart x,y End)  fill is used for color
#redline = canvas.create_line(0,500,500,0,fill='red',width=5)
# we give a name like redline
#canvas.create_rectangle(50,50,250,250,fill='purple')
#canvas.create_polygon(250,0,500,500,0,500,fill='yellow',outline='black',width=5)
#canvas.create_arc(0,0,500,500,fill='green',style=PIESLICE)#style used for which type of arc we need

canvas.create_arc(0,0,500,500,fill='red',extent=180,width=10) #(start)is diection (extend) used for size
canvas.create_arc(0,0,500,500,fill='white',start=180,extent=180,width=10)
canvas.create_oval(190,190,310,310,fill="white",width=10)
canvas.pack()


window.mainloop()