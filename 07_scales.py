from tkinter import *

def submit():
    print(f'The temprature is : {str(scale_.get())}')# The scale return a integer convert to str

window = Tk()

# hotimage = PhotoImage(file="")        # used for add  a image remmber that the image is png
# hotlabel = Label(image=hotimage)
# hotlabel.pack()


scale_ = Scale(window,from_=100,
               to=0,
               length=600,            # lenght of scale
               orient=VERTICAL,       # show how the lenght is vertical or horzantial
               font=('Consolas',20),  # font & size of scale
               tickinterval= 10,      # adds a numeric indicators for value
             # showvalue=0,           # hide the currentvalue
               resolution=5,          # increment the slider
               troughcolor='#69EAFF',
               fg='#FF1C00',
               bg='#111111'
               )
scale_.pack()

# coldimage = PhotoImage(file="")        # used for add  a image remmber that the image is png
# coldlabel = Label(image=coldimage)
# coldlabel.pack()

button = Button(window,text="Submit",command=submit,font=('Arial',20)).pack(side='left')









window.mainloop()