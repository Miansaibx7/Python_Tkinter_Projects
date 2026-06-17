from tkinter import *

def Buttons_press(num):
    global equation_text
    equation_text = equation_text + str(num)
    equation_label.set(equation_text)
def Equal():
    global equation_text
    try:
        total = str(eval(equation_text))
        equation_label.set(total)
        equation_text = total
    except SyntaxError:
        equation_label.set('Syntax Error')
        equation_text = ""
    except ZeroDivisionError:
        equation_label.set('arithmetic error')
        equation_text = ""

def Clear():
    global equation_text
    equation_label.set("")
    equation_text = ""

window = Tk()

window.title("Calculator Program")
window.geometry('350x350')

equation_text = ""  # this empty string is used for show the calculator in start empty

equation_label = StringVar()

label = Label(window,textvariable=equation_label,font=('Arial',25),bg="white",width=26,height=2)
label.pack()

frame_of = Frame(window)
frame_of.pack()

button_1 = Button(frame_of,text=1,width=5,height=2,font=35,
                command=lambda:Buttons_press(1))
button_1.grid(row=0,column=0)

button_2 = Button(frame_of,text=2,width=5,height=2,font=35,
                command=lambda:Buttons_press(2))
button_2.grid(row=0,column=1)

button_3 = Button(frame_of,text=3,width=5,height=2,font=35,
                command=lambda:Buttons_press(3))
button_3.grid(row=0,column=2)

button_4 = Button(frame_of,text=4,width=5,height=2,font=35,
                command=lambda:Buttons_press(4))
button_4.grid(row=1,column=0)

button_5 = Button(frame_of,text=5,width=5,height=2,font=35,
                command=lambda:Buttons_press(5))
button_5.grid(row=1,column=1)

button_6 = Button(frame_of,text=6,width=5,height=2,font=35,
                command=lambda:Buttons_press(6))
button_6.grid(row=1,column=2)

button_7 = Button(frame_of,text=7,width=5,height=2,font=35,
                command=lambda:Buttons_press(7))
button_7.grid(row=2,column=0)

button_8 = Button(frame_of,text=8,width=5,height=2,font=35,
                command=lambda:Buttons_press(8))
button_8.grid(row=2,column=1)

button_9 = Button(frame_of,text=9,width=5,height=2,font=35,
                command=lambda:Buttons_press(9))
button_9.grid(row=2,column=2)

button_0 = Button(frame_of,text=0,width=5,height=2,font=35,
                command=lambda:Buttons_press(0))
button_0.grid(row=3,column=0)

button_pluse = Button(frame_of,text="+",width=5,height=2,font=35,
                command=lambda:Buttons_press("+"))
button_pluse.grid(row=0,column=3)

button_minus = Button(frame_of,text="-",width=5,height=2,font=35,
                command=lambda:Buttons_press("-"))
button_minus.grid(row=1,column=3)

button_multiple = Button(frame_of,text="*",width=5,height=2,font=35,
                command=lambda:Buttons_press("*"))
button_multiple.grid(row=2,column=3)

button_divide = Button(frame_of,text="/",width=5,height=2,font=35,
                command=lambda:Buttons_press("/"))
button_divide.grid(row=3,column=3)

button_decimal = Button(frame_of,text=".",width=5,height=2,font=35,
                command=lambda:Buttons_press("."))
button_decimal.grid(row=3,column=1)

button_equal = Button(frame_of,text="=",width=5,height=2,font=35,
                command=Equal)
button_equal.grid(row=3,column=2)

button_clear = Button(frame_of,text="Clear",width=5,height=2,font=35,
                command=Clear)
button_clear.grid(row=4,column=0)







window.mainloop()