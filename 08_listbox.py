# listbox = A listing of selectable text items within it's own container
from tkinter import *

window =Tk()

def submitdata():
    food = []
    for index in listbox.curselection():
        food.insert(index,listbox.get(index))
        print("You have ordered:")
        for index in food :
            print(index)
    #print(listbox.get(listbox.curselection()))# use for single item selction in a listbox

def add_data():
    listbox.insert(listbox.size(),entrybox.get())
    listbox.config(height=listbox.size())

def delete_data():
    for index in reversed(listbox.curselection()):
        listbox.delete(index)
    listbox.config(height=listbox.size())

listbox = Listbox(window,
                  bg='#f7ffde',
                  font=("Constantia",25),
                  width=12,
                  selectmode=MULTIPLE        # Used for select multiple items in lisbox
                  )
listbox.pack()

listbox.insert(1,"Pizza")
listbox.insert(2,"Pasta")
listbox.insert(3,"garlic bread")
listbox.insert(4,"soup")
listbox.insert(5,"salad")

listbox.config(height=listbox.size())
# entrybox
entrybox = Entry(window)
entrybox.pack()

# button
submitbutton = Button(window,text="submit",font=('Constantia',15),command=submitdata)
submitbutton.pack()

addbutton = Button(window,text="add",font=('Constantia',15),command=add_data)
addbutton.pack()

deletebutton = Button(window,text="delete",font=('Constantia',15),command=delete_data)
deletebutton.pack()






window.mainloop()