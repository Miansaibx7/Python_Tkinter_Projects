from tkinter import *
import time

window = Tk()

WIDTH = 500
HEIGHT = 500

canvas = Canvas(window, width=WIDTH, height=HEIGHT)
canvas.pack()

# Set balls with proper sizes:
hardball   = canvas.create_oval(100, 100, 150, 150, fill="red", width=2)   # size: 50x50
tapeball   = canvas.create_oval(200, 200, 250, 250, fill="green", width=2) # size: 50x50
basketball = canvas.create_oval(300, 50, 400, 150, fill="brown", width=2)  # size: 100x100
ovaleball  = canvas.create_oval(50, 300, 120, 370, fill="blue", width=2)   # size: 70x70
football   = canvas.create_oval(400, 200, 460, 260, fill="white", width=2) # size: 60x60

balls = [hardball, tapeball, basketball, ovaleball, football]

# Each ball has its own velocity
velocities = {
    hardball: [1, 2],
    tapeball: [-2, 1],
    basketball: [2, -1],
    ovaleball: [-1, -2],
    football: [1, 1]
}

while True:
    for ball in balls:
        vx, vy = velocities[ball]
        canvas.move(ball, vx, vy)
        x1, y1, x2, y2 = canvas.coords(ball)

        # Bounce horizontally
        if x1 <= 0 or x2 >= WIDTH:
            velocities[ball][0] = -vx
        # Bounce vertically
        if y1 <= 0 or y2 >= HEIGHT:
            velocities[ball][1] = -vy

    window.update()
    time.sleep(0.01)

window.mainloop()
