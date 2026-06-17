from tkinter import *
from tkinter import ttk

window = Tk()
window.geometry('420x420')
notebook = ttk.Notebook(window,) # widget that manages a collection of window/displays

tab1 = Frame(notebook) # new frame for tab 1
tab2 = Frame(notebook) # new frame for tab 2

notebook.add(tab1,text="Tab 1")   # add the tab to the notebook
notebook.add(tab2,text='Tab 2')
notebook.pack(expand=True,fill='both') # expand = expand to fill any space not otherwise used
                                       # fill = fill space on x and y axis
Label(tab1,text="Hello, this is tab1",width=50,height=25).pack()
Label(tab2,text="Goodbye, this is tab2",width=50,height=25).pack()



window.mainloop()