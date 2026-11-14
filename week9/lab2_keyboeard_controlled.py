import tkinter as tk

root = tk.Tk()
root.title("Keyboard Controlled Player")
root.geometry("600x450")

canvas_width = 550
canvas_height = 330

player_size = 30
speed = 10
shift_speed = 20

x = 100
y = 100

canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="white")
canvas.pack(pady=10)

player = canvas.create_rectangle(
    x, y,
    x + player_size, y + player_size,
    fill="blue"
)

coordinates = tk.Label(root, text="X: 100, Y: 100", font=("Arial", 12))
coordinates.pack()


def update_coordinates():
    coordinates.config(text=f"X: {x}, Y: {y}")


def move_player(event):
    global x, y

    current_speed = shift_speed if event.state & 0x0001 else speed

    if event.keysym == "Up":
        y -= current_speed

    elif event.keysym == "Down":
        y += current_speed

    elif event.keysym == "Left":
        x -= current_speed

    elif event.keysym == "Right":
        x += current_speed

    x = max(0, min(x, canvas_width - player_size))
    y = max(0, min(y, canvas_height - player_size))

    canvas.coords(
        player,
        x, y,
        x + player_size,
        y + player_size
    )

    update_coordinates()


def reset_player(event=None):
    global x, y

    x = 100
    y = 100

    canvas.coords(
        player,
        x, y,
        x + player_size,
        y + player_size
    )

    update_coordinates()


root.bind_all("<KeyPress>", move_player)
root.bind_all("<KeyPress-r>", reset_player)
root.bind_all("<KeyPress-R>", reset_player)

root.mainloop()