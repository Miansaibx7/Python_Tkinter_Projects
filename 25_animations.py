from tkinter import *
import time

WIDTH = 500   # This is constant we set of  for the height
HEIGHT = 500
xvelocity = 3
yvelocity = 2   # change in the velocity it move in different direction
window = Tk()

canvas = Canvas(window,width=WIDTH,height=HEIGHT)
canvas.pack()

# Add a background  image
background_image = PhotoImage(file='25.png')
background = canvas.create_image(0,0,image=background_image,anchor=NW)

photo_image = PhotoImage(file='25.animations.png')
my_image = canvas.create_image(0,0,image=photo_image,anchor=NW)

image_width = photo_image.width()
image_height = photo_image.height()

while True:      # means when we runing this loop its continues run this loop
    coordinates = canvas.coords(my_image)
    print(coordinates)
#In this condition the coordinates of[x]is less than or equal to the constant width
# and subtract form the image size means when the image go to end of x-axis it returns back   
    if (coordinates[0]>=WIDTH-image_width) or coordinates[0]<0:
        xvelocity = -xvelocity

# also same but for y-axis
    if (coordinates[1]>=HEIGHT-image_height) or coordinates[1]<0:
        yvelocity = -yvelocity
    canvas.move(my_image,xvelocity,yvelocity) # used for move the image
    window.update()        # anychange update it again and again
    time.sleep(0.01)


window.mainloop()