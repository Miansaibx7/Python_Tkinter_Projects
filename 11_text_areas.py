# text widgets = function like a text area, you can enter multiple lines of text.
from tkinter import *

def submit():
    data = text.get("1.0",END)
    print(f"Your data is: {data}")

window = Tk()

text = Text(window,
            bg="yellow",
            font=('Ink Free',10),
            height=10,
            width=50,
            padx=20,          # text start from x-axis
            pady=20,
            fg='purple')      # color of text
text.pack()

# button
button = Button(window,text="Submit",command=submit,font=('Arial',20)).pack(side="left")





window.mainloop()