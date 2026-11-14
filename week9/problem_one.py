import tkinter as tk

root = tk.Tk()
root.title("Mouse Drawing Pad")
root.geometry("800x600")

brush_size = 5

canvas = tk.Canvas(root, bg="white", width=780, height=480)
canvas.pack(pady=10)

coordinates = tk.Label(root, text="Mouse Position: X: 0, Y: 0", font=("Arial", 12))
coordinates.pack()

def draw(event):
    x = event.x
    y = event.y

    canvas.create_oval(
        x - brush_size,
        y - brush_size,
        x + brush_size,
        y + brush_size,
        fill="black",
        outline="black"
    )

    coordinates.config(text=f"Mouse Position: X: {x}, Y: {y}")


def update_coordinates(event):
    coordinates.config(text=f"Mouse Position: X: {event.x}, Y: {event.y}")


def clear_canvas():
    canvas.delete("all")


def erase(event):
    x = event.x
    y = event.y

    nearby_items = canvas.find_overlapping(
        x - 15, y - 15,
        x + 15, y + 15
    )

    for item in nearby_items:
        canvas.delete(item)


canvas.bind("<B1-Motion>", draw)
canvas.bind("<Motion>", update_coordinates)
canvas.bind("<Button-3>", erase)

clear_button = tk.Button(
    root,
    text="Clear Canvas",
    command=clear_canvas,
    font=("Arial", 12),
    bg="red",
    fg="white"
)

clear_button.pack(pady=10)

root.mainloop()