import tkinter as tk

root = tk.Tk()
root.title("Bouncing Ball")
root.geometry("600x500")

canvas_width = 550
canvas_height = 350

canvas = tk.Canvas(
    root,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack(pady=10)

ball_size = 30

x = 100
y = 100

dx = 4
dy = 4

speed = 20
running = False

ball = canvas.create_oval(
    x, y,
    x + ball_size, y + ball_size,
    fill="blue"
)


def animate():
    global x, y, dx, dy

    if running:
        x += dx
        y += dy

        if x <= 0 or x + ball_size >= canvas_width:
            dx = -dx

        if y <= 0 or y + ball_size >= canvas_height:
            dy = -dy

        canvas.coords(
            ball,
            x, y,
            x + ball_size, y + ball_size
        )

        root.after(speed, animate)


def start():
    global running

    if not running:
        running = True
        animate()


def pause():
    global running
    running = False


def reset():
    global x, y, dx, dy, running

    running = False

    x = 100
    y = 100

    dx = 4
    dy = 4

    canvas.coords(
        ball,
        x, y,
        x + ball_size, y + ball_size
    )


def faster():
    global speed

    if speed > 5:
        speed -= 5


def slower():
    global speed

    speed += 5


button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Start", command=start).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Pause", command=pause).grid(row=0, column=1, padx=5)

tk.Button(button_frame, text="Reset", command=reset).grid(row=0, column=2, padx=5)

tk.Button(button_frame, text="Faster", command=faster).grid(row=0, column=3, padx=5)

tk.Button(button_frame, text="Slower", command=slower).grid(row=0, column=4, padx=5)


root.mainloop()