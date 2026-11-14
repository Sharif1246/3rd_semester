import tkinter as tk
import random

# Main Window
root = tk.Tk()
root.title("Catch the Target Game")
root.geometry("750x650")
root.resizable(False, False)

# Game Settings
canvas_width = 700
canvas_height = 450

player_size = 30
ball_size = 25

player_x = 100
player_y = 100

ball_x = 300
ball_y = 150

ball_dx = 4
ball_dy = 3

speed = 20
score = 0
running = False

after_id = None

# Canvas Frame
canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

canvas = tk.Canvas(
    canvas_frame,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack()

# Player Object
player = canvas.create_rectangle(
    player_x,
    player_y,
    player_x + player_size,
    player_y + player_size,
    fill="blue",
    tags=("player", "game_object")
)

# Moving Ball
ball = canvas.create_oval(
    ball_x,
    ball_y,
    ball_x + ball_size,
    ball_y + ball_size,
    fill="red",
    tags=("ball", "game_object")
)

# Target Object
target_x = 500
target_y = 300

target = canvas.create_oval(
    target_x,
    target_y,
    target_x + 25,
    target_y + 25,
    fill="green",
    tags=("target", "game_object")
)

# Status Frame
status_frame = tk.Frame(root)
status_frame.pack(pady=5)

score_label = tk.Label(
    status_frame,
    text="Score: 0",
    font=("Arial", 13)
)
score_label.grid(row=0, column=0, padx=15)

coordinate_label = tk.Label(
    status_frame,
    text="X: 100, Y: 100",
    font=("Arial", 13)
)
coordinate_label.grid(row=0, column=1, padx=15)

status_label = tk.Label(
    status_frame,
    text="Status: Paused",
    font=("Arial", 13)
)
status_label.grid(row=0, column=2, padx=15)


# Update Information
def update_info():
    coordinate_label.config(
        text=f"X: {player_x}, Y: {player_y}"
    )

    score_label.config(
        text=f"Score: {score}"
    )


# Move Player
def move_player(event):
    global player_x, player_y

    step = 10

    key = event.keysym.lower()

    if key in ("up", "w"):
        player_y -= step

    elif key in ("down", "s"):
        player_y += step

    elif key in ("left", "a"):
        player_x -= step

    elif key in ("right", "d"):
        player_x += step

    else:
        return

    # Boundary Detection
    player_x = max(0, min(player_x, canvas_width - player_size))
    player_y = max(0, min(player_y, canvas_height - player_size))

    canvas.coords(
        player,
        player_x,
        player_y,
        player_x + player_size,
        player_y + player_size
    )

    check_collision()
    update_info()


# Set Target Using Mouse
def set_target(event):
    global target_x, target_y

    target_x = max(0, min(event.x - 12, canvas_width - 25))
    target_y = max(0, min(event.y - 12, canvas_height - 25))

    canvas.coords(
        target,
        target_x,
        target_y,
        target_x + 25,
        target_y + 25
    )


# Drag Player Using Mouse
def drag_player(event):
    global player_x, player_y

    player_x = max(
        0,
        min(event.x - player_size // 2, canvas_width - player_size)
    )

    player_y = max(
        0,
        min(event.y - player_size // 2, canvas_height - player_size)
    )

    canvas.coords(
        player,
        player_x,
        player_y,
        player_x + player_size,
        player_y + player_size
    )

    check_collision()
    update_info()


# Check Player and Target Collision
def check_collision():
    global score, target_x, target_y

    player_box = canvas.bbox(player)
    target_box = canvas.bbox(target)

    if player_box and target_box:

        if not (
            player_box[2] < target_box[0] or
            player_box[0] > target_box[2] or
            player_box[3] < target_box[1] or
            player_box[1] > target_box[3]
        ):

            score += 1

            target_x = random.randint(0, canvas_width - 25)
            target_y = random.randint(0, canvas_height - 25)

            canvas.coords(
                target,
                target_x,
                target_y,
                target_x + 25,
                target_y + 25
            )

            update_info()


# Animation
def animate():
    global ball_x, ball_y
    global ball_dx, ball_dy, after_id

    if not running:
        return

    ball_x += ball_dx
    ball_y += ball_dy

    # Horizontal Boundary
    if ball_x <= 0 or ball_x + ball_size >= canvas_width:
        ball_dx = -ball_dx

    # Vertical Boundary
    if ball_y <= 0 or ball_y + ball_size >= canvas_height:
        ball_dy = -ball_dy

    canvas.coords(
        ball,
        ball_x,
        ball_y,
        ball_x + ball_size,
        ball_y + ball_size
    )

    after_id = root.after(speed, animate)


# Start Game
def start_game():
    global running

    if not running:
        running = True
        status_label.config(text="Status: Running")
        animate()


# Pause Game
def pause_game():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    status_label.config(text="Status: Paused")


# Reset Game
def reset_game():
    global player_x, player_y
    global ball_x, ball_y
    global ball_dx, ball_dy
    global target_x, target_y
    global score, running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    player_x = 100
    player_y = 100

    ball_x = 300
    ball_y = 150

    ball_dx = 4
    ball_dy = 3

    target_x = 500
    target_y = 300

    score = 0

    canvas.coords(
        player,
        player_x,
        player_y,
        player_x + player_size,
        player_y + player_size
    )

    canvas.coords(
        ball,
        ball_x,
        ball_y,
        ball_x + ball_size,
        ball_y + ball_size
    )

    canvas.coords(
        target,
        target_x,
        target_y,
        target_x + 25,
        target_y + 25
    )

    status_label.config(text="Status: Reset")

    update_info()


# Controls Frame
controls_frame = tk.Frame(root)
controls_frame.pack(pady=10)

tk.Button(
    controls_frame,
    text="Start",
    width=12,
    command=start_game
).grid(row=0, column=0, padx=5)

tk.Button(
    controls_frame,
    text="Pause",
    width=12,
    command=pause_game
).grid(row=0, column=1, padx=5)

tk.Button(
    controls_frame,
    text="Reset",
    width=12,
    command=reset_game
).grid(row=0, column=2, padx=5)


# Instructions Frame
instructions_frame = tk.Frame(root)
instructions_frame.pack(pady=5)

instructions = tk.Label(
    instructions_frame,
    text="Arrow Keys / WASD: Move Player | Mouse Click: Set Target | Drag: Move Player | Space: Start/Pause | R: Reset",
    font=("Arial", 10)
)

instructions.pack()


# Mouse Events
canvas.bind("<Button-1>", set_target)
canvas.tag_bind("player", "<B1-Motion>", drag_player)

# Keyboard Events
def keyboard_control(event):
    if event.keysym.lower() == "space":
        if running:
            pause_game()
        else:
            start_game()

    elif event.keysym.lower() == "r":
        reset_game()

    else:
        move_player(event)


root.bind_all("<KeyPress>", keyboard_control)

root.mainloop()