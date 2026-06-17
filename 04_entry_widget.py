from tkinter import *

# entry widget = textbox that accepts a single line of user input

def submit():
    username = entry.get()       #gets entry text
    print(f"Hello...{username}")

def delete():
    entry.delete(0,END)    # deletes the line of text

def backspace():
    entry.delete(len(entry.get())-1,END)  # deletes the last character


window = Tk()

delete = Button(window,text="delete",command=delete).pack(side="right")
submit = Button(window,text="submit",command=submit).pack(side='right')
backspace= Button(window,text="backspace",command=backspace).pack(side='right')


entry  = Entry()
entry.config(font=('Ink Free',50))
entry.config(bg='black')
entry.config(fg='#00FF00')
# entry.insert(0,'Hello world')
entry.config(width=(10))
# entry.config(show='*')
entry.pack()




window.mainloop()