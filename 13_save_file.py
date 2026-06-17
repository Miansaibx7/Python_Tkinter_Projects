from tkinter import *
from tkinter import filedialog

def savefile():
    # filepath = filedialog.asksaveasfile() # only save file
    # filetext = str(text.get(1.0,END))
    # filepath.write(filetext)
    # filepath.close()

    #default:
    # filepath = filedialog.asksaveasfile(defaultextension=".txt", # Now set any extension
    #                                     filetypes=[('Text file','txt'), # any type name of file we save
    #                                                ('HTML file','.html',),
    #                                                ("All file",".*")
    #                                                ]) 
    
    # For select a folder we use this
    filepath = filedialog.asksaveasfile(initialdir="D:\\TKINTER", 
                                        defaultextension='.txt',    # Now set any extension
                                        filetypes=[('Text file','txt'), # any type name of file we save
                                                   ('HTML file','.html',),
                                                   ("All file",".*")
                                                   ]) 

  #  filetext = str(text.get(1.0,END))
    filetext = input('Enter some text I guess:') #this line will add a text directly into our txt file
    filepath.write(filetext)
    filepath.close()


window = Tk()


button = Button(text='Save',command=savefile).pack()

# text widgets
text = Text(window,)
text.pack()

window.mainloop()