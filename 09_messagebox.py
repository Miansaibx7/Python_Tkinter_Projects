
from tkinter import *
from tkinter import messagebox # import messagebox library

def Click():
    # messagebox.showinfo(title='this is an info message box',message='you are a person')
    # messagebox.showwarning(title='WARNING',message='You have A virus')
    # messagebox.showerror(title='ERROR',message='SOMETHING WENT WRONG')

#    if messagebox.askokcancel(title='Do you want to do the thing',message='Do you want the thing do'):
#       print('You did a thing')
#    else:
#       print('You canceled a thing! :(')

#    if messagebox.askretrycancel(title='ask or cancel',message='Do you want to retry'):
#       print('You retried a thing')
#    else:
#       print('You canceled a thing! :(')

#   if messagebox.askyesno(title="Yes or No",message="Do you like a cake"):
#     print("I like a cake")
#   else:
#     print("why don't like a cake")

#   answer = messagebox.askquestion(title="Ask Question",message="Do you like a pie?")
#   if (answer == 'yes'):
#     print('I like pie too')
#   else:
#     print("Why do you not like pie?")
    
 answer = messagebox.askyesnocancel(title="Yes no cancel",message='Do you like to code',icon='info')
 if answer == True:
  print('You like to code:')
 elif answer == False:
  print('Then why are you watching a video on coding')
 else:
  print('You have dodged the question')

    

window = Tk()

button = Button(window,command=Click,text="Click Me").pack()

# messagebox = messagebox(window,)










window.mainloop()