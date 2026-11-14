import tkinter as tk
import random

root = tk.Tk()
root.title("Catch the Moving Ball")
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

# Ball properties
ball_size = 30

x = 100
y = 100

dx = 4
dy = 4

speed = 20
score = 0

running = True

# Create ball
ball = canvas.create_oval(
    x, y,
    x + ball_size,
    y + ball_size,
    fill="red",
    tags="ball"
)

# Score Label
score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 16)
)
score_label.pack(pady=10)


def move_ball():
    global x, y, dx, dy

    if running:

        x += dx
        y += dy

        # Horizontal boundary detection
        if x <= 0 or x + ball_size >= canvas_width:
            dx = -dx

        # Vertical boundary detection
        if y <= 0 or y + ball_size >= canvas_height:
            dy = -dy

        canvas.coords(
            ball,
            x, y,
            x + ball_size,
            y + ball_size
        )

        root.after(speed, move_ball)


def catch_ball(event):
    global x, y, score, dx, dy, speed

    score += 1

    score_label.config(text=f"Score: {score}")

    # Move ball to a random position
    x = random.randint(0, canvas_width - ball_size)
    y = random.randint(0, canvas_height - ball_size)

    canvas.coords(
        ball,
        x, y,
        x + ball_size,
        y + ball_size
    )

    # Increase speed after every 3 successful clicks
    if score % 3 == 0:
        if speed > 5:
            speed -= 5


def reset_game():
    global x, y, dx, dy, speed, score, running

    x = 100
    y = 100

    dx = 4
    dy = 4

    speed = 20
    score = 0

    running = True

    score_label.config(text="Score: 0")

    canvas.coords(
        ball,
        x, y,
        x + ball_size,
        y + ball_size
    )


# Detect clicks on the ball
canvas.tag_bind(ball, "<Button-1>", catch_ball)

# Reset Button
reset_button = tk.Button(
    root,
    text="Reset Game",
    command=reset_game,
    font=("Arial", 12)
)
reset_button.pack(pady=10)

# Start animation
move_ball()

root.mainloop()