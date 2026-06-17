from tkinter import *
from tkinter import filedialog

def openfile():
    # filepath = filedialog.askopenfilename() # open any file of notebook
    # file_1 = open(filepath,'r')
    # print(file_1.read())
    # file_1.close()
                                         # to open a folder
    filepath = filedialog.askopenfilename(initialdir='D:\\Numpy',title="open file",
                filetypes=(("text file","*.txt"),("all file","*.*"))) # this line of code use for to open all file also text file
    file_1 = open(filepath,'r')
    print(file_1.read())
    file_1.close()


window = Tk()

button = Button(text="open file",command=openfile).pack()


window.mainloop()