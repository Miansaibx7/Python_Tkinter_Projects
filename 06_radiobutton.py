# radio button = similar to checkbox, but you can only select one from a group

from tkinter import *

def order():
    if (x.get()==0):
        print('you ordered Pizza')
    elif (x.get()==1):
        print('You ordered a hamburger!')
    elif (x.get()==2):
        print('You ordered a hotdog!')
    else:
        print('huh?')


window = Tk()

x =IntVar()
food = ['pizza','hamburger','hotdog']

# pizzaimage = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\pizza.png")
# hamburgerimage = PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\burger.png")
# hotdogimage= PhotoImage(file="C:\\Users\\Mian Saib\\Downloads\\dog.png")
# foodimage = [pizzaimage,hamburgerimage,hotdogimage]

for index in range(len(food)):
    radiobutton = Radiobutton(window,
                              text=food[index], # add a text to radiobutton
                              variable=x,       # groups the radiobutton together if they share
                              value=index,      # assigns each radiobutton a different value
                              padx=20,          # add padding on x-axis
                              font=('Impact',50),
                              indicatoron=0,    # eliminate circle indicators
                              width=375,        # sets  width of radiobuttons
                              command=order)        
                              #image=foodimage[index]) add image to a radiobutton
    radiobutton.pack(anchor='w')









window.mainloop()