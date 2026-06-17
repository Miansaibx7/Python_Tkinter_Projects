from tkinter import *
import random

def next_turn(row,column):
    global player

    if buttons[row][column]['text'] == "" and check_winner() is False:

        buttons[row][column]['text'] = player

        if check_winner() is False:
            player = players[1] if player == players[0] else players[0]
            label.config(text=(player + " Turn"))

        elif check_winner() is True:
            label.config(text=(player + " Wins!"))

        elif check_winner() == "Tie":
            label.config(text="Tie!")

def check_winner():
    # Check rows
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            return True

    # Check columns
    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            return True

    # Check diagonals
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        return True

    if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        return True

    if empty_spaces() is False:
        return "Tie"

    return False

def empty_spaces():
    spaces = 9
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != "":
                spaces -= 1
    if spaces == 0:
        return False
    else:
        return True

def new_game():
    global player
    player = random.choice(players)
    label.config(text=player + " Turn")

    for row in range(3):
        for column in range(3):
            buttons[row][column]['text'] = ""

window = Tk()
window.title("TIC-TAC-TOE")
# window.geometry('400x450')

players = ['X','O']
player = random.choice(players)

buttons = [[0,0,0],
           [0,0,0],
           [0,0,0]]

label = Label(text=player + " Turn", font=('consolas', 30))
label.pack(side='top')

restart_button = Button(window, text="Restart", command=new_game, font=("Ink Free", 20))
restart_button.pack(side='top')

frame = Frame(window)
frame.pack()

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(frame, text='', font=('consolas', 40),
                                      width=5, height=2,
                                      command=lambda r=row, c=column: next_turn(r, c))
        buttons[row][column].grid(row=row, column=column)

window.mainloop()
