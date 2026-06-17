from tkinter import *
from tkinter import filedialog

def Openfile():
    filepath = filedialog.askopenfilename()  # Changed from askopenfile()
    if filepath:  # Check if user didn't cancel
        try:
            with open(filepath, 'r') as file:
                content = file.read()
                print(content)  # Or display in a text widget
        except Exception as e:
            print(f"Error opening file: {e}")

def Savefile():
    filepath = filedialog.asksaveasfilename(
        defaultextension='.txt',
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if filepath:
        try:
            with open(filepath, 'w') as file:
                text_to_save = 'Your content here'  # Replace with actual content
                file.write(text_to_save)
                print(f"File saved successfully: {filepath}")
        except Exception as e:
            print(f"Error saving file: {e}")

def Quit():
    window.destroy()


def Cut():
    print('You cut some text')

def Copy():
    print('You copy some text')

def Paste():
    print('You Paste some text')

window = Tk()

openimage = PhotoImage(file="")
saveimage = PhotoImage(file="")
exitimage = PhotoImage(file="")

menubar = Menu(window)
window.config(menu=menubar)

fileMenu = Menu(menubar,tearoff=0,font=("MV Boli",15)) # join to the menubar, tearoff command used to remove the line
menubar.add_cascade(label='File',menu=fileMenu) # cascade used for top of menubar
fileMenu.add_command(label='Open',command=Openfile,image=openimage, compound='left') #image open the image to used compound to show text
fileMenu.add_command(label='Save',command=Savefile)
fileMenu.add_separator()             # used to separator the command
fileMenu.add_command(label='Exit',command=Quit)

editMenu = Menu(menubar,tearoff=0,font=("MV Boli",15)) # join to the menubar, tearoff command used to remove the line
menubar.add_cascade(label="Edit",menu=editMenu) # cascade used for top of menubar
editMenu.add_command(label='Cut',command=Cut) # command used for to add in a list
editMenu.add_command(label='Copy',command=Copy)
editMenu.add_separator()
editMenu.add_command(label='Paste',command=Paste)




window.mainloop()