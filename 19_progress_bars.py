from tkinter import *
from tkinter.ttk import *
import time

def Start():
    # tasks = 10
    # x = 0
    # while (x<tasks):     # now the value of task increment 10.....up 100 due to (bar function)
    #     time.sleep(1)     # wait 1 second the completion of every task until the completion
    #     bar['value']+= 10
    #     x += 1          # the value of x increment step by step up completion
    #     percent.set(str(int((x/tasks)*100))+'%')
    #     text.set(str(x)+ '/' +str(tasks)+'tasks completed')
    #     window.update_idletasks() # this will update the window of every iltreastion



      GB = 100
      download = 0
      speed = 1
      while (download<GB):     # now the value of task increment 10.....up 100 due to (bar function)
        time.sleep(0.05)     # wait 1 second the completion of every task until the completion
        bar['value']+= (speed/GB)*100
        download += speed          # the value of x increment step by step up completion
        percent.set(str(int((download/GB)*100))+'%')
        text.set(str(download)+ '/' +str(GB)+'GB completed')
        window.update_idletasks() 

    

window = Tk()

percent = StringVar()     # thats allow percent to update some new text
text = StringVar()

bar = Progressbar(window,orient=HORIZONTAL,length=300)
bar.pack(pady=10)

percentlabel = Label(window,textvariable=percent)
percentlabel.pack()

textlabel = Label(window,textvariable=text)
textlabel.pack()

button = Button(window,text="download",command=Start)
button.pack()

window.mainloop()