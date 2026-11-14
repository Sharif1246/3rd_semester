import tkinter as tk

root = tk.Tk()
root.title("Interactive Animation")
root.geometry("750x600")

canvas_width = 700
canvas_height = 400

player_size = 30
x = 100
y = 100

dx = 4
dy = 4

speed = 20
running = False

# Main Canvas Frame
canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

canvas = tk.Canvas(
    canvas_frame,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack()

# Create Player
player = canvas.create_rectangle(
    x, y,
    x + player_size, y + player_size,
    fill="blue"
)

# Create Automatic Ball
ball_x = 300
ball_y = 150
ball_size = 25

ball_dx = 4
ball_dy = 3

ball = canvas.create_oval(
    ball_x, ball_y,
    ball_x + ball_size,
    ball_y + ball_size,
    fill="red"
)

# Create Target
target = None

# Status Frame
status_frame = tk.Frame(root)
status_frame.pack(pady=10)

status_label = tk.Label(
    status_frame,
    text="Status: Paused",
    font=("Arial", 12)
)
status_label.pack()

coordinate_label = tk.Label(
    status_frame,
    text="X: 100, Y: 100",
    font=("Arial", 12)
)
coordinate_label.pack()

speed_label = tk.Label(
    status_frame,
    text="Speed: 4",
    font=("Arial", 12)
)
speed_label.pack()


def update_info():
    coordinate_label.config(text=f"X: {x}, Y: {y}")
    speed_label.config(text=f"Speed: {speed}")


def move_player(event):
    global x, y

    if event.keysym == "Up":
        y -= 10

    elif event.keysym == "Down":
        y += 10

    elif event.keysym == "Left":
        x -= 10

    elif event.keysym == "Right":
        x += 10

    x = max(0, min(x, canvas_width - player_size))
    y = max(0, min(y, canvas_height - player_size))

    canvas.coords(
        player,
        x, y,
        x + player_size,
        y + player_size
    )

    update_info()


def set_target(event):
    global target

    if target is not None:
        canvas.delete(target)

    target = canvas.create_oval(
        event.x - 10,
        event.y - 10,
        event.x + 10,
        event.y + 10,
        fill="green"
    )


def start_drag(event):
    global x, y

    x = event.x - player_size // 2
    y = event.y - player_size // 2

    x = max(0, min(x, canvas_width - player_size))
    y = max(0, min(y, canvas_height - player_size))

    canvas.coords(
        player,
        x, y,
        x + player_size,
        y + player_size
    )

    update_info()


def animate():
    global ball_x, ball_y, ball_dx, ball_dy

    if running:

        ball_x += ball_dx
        ball_y += ball_dy

        if ball_x <= 0 or ball_x + ball_size >= canvas_width:
            ball_dx = -ball_dx

        if ball_y <= 0 or ball_y + ball_size >= canvas_height:
            ball_dy = -ball_dy

        canvas.coords(
            ball,
            ball_x, ball_y,
            ball_x + ball_size,
            ball_y + ball_size
        )

        root.after(speed, animate)


def start():
    global running

    if not running:
        running = True
        status_label.config(text="Status: Running")
        animate()


def pause():
    global running

    running = False
    status_label.config(text="Status: Paused")


def reset():
    global x, y, ball_x, ball_y
    global ball_dx, ball_dy, running, target

    running = False

    x = 100
    y = 100

    ball_x = 300
    ball_y = 150

    ball_dx = 4
    ball_dy = 3

    canvas.coords(
        player,
        x, y,
        x + player_size,
        y + player_size
    )

    canvas.coords(
        ball,
        ball_x, ball_y,
        ball_x + ball_size,
        ball_y + ball_size
    )

    if target is not None:
        canvas.delete(target)
        target = None

    status_label.config(text="Status: Reset")
    update_info()


def faster():
    global speed

    if speed > 5:
        speed -= 5

    update_info()


def slower():
    global speed

    speed += 5
    update_info()


# Mouse Events
canvas.bind("<Button-1>", set_target)
canvas.bind("<B1-Motion>", start_drag)

# Keyboard Events
root.bind_all("<Up>", move_player)
root.bind_all("<Down>", move_player)
root.bind_all("<Left>", move_player)
root.bind_all("<Right>", move_player)

# Controls Frame
controls_frame = tk.Frame(root)
controls_frame.pack(pady=10)

tk.Button(
    controls_frame,
    text="Start",
    width=10,
    command=start
).grid(row=0, column=0, padx=5)

tk.Button(
    controls_frame,
    text="Pause",
    width=10,
    command=pause
).grid(row=0, column=1, padx=5)

tk.Button(
    controls_frame,
    text="Reset",
    width=10,
    command=reset
).grid(row=0, column=2, padx=5)

tk.Button(
    controls_frame,
    text="Faster",
    width=10,
    command=faster
).grid(row=0, column=3, padx=5)

tk.Button(
    controls_frame,
    text="Slower",
    width=10,
    command=slower
).grid(row=0, column=4, padx=5)

root.mainloop()