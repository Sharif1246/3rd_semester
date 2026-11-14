import tkinter as tk
class MouseEventTracker:
 def __init__(self, root):
    self.root = root
    self.root.title("Practical Lab 1 - Mouse Event Tracker")
    self.root.geometry("700x520")
    self.double_click_count = 0
 # Large Frame: the area that tracks the mouse
    self.frame = tk.Frame(root, bg="#cfe8ff", relief="sunken",
    bd=3, cursor="crosshair")
    self.frame.pack(fill="both", expand=True, padx=10, pady=10)
 # Feedback labels (all feedback is shown inside the GUI)
    self.coord_label = tk.Label(root, text="Position: x = -, y = -",
    font=("Arial", 14))
    self.coord_label.pack(pady=2)
    self.click_label = tk.Label(root, text="Click: none",
    font=("Arial", 14))
    self.click_label.pack(pady=2)
    self.double_label = tk.Label(root, text="Double clicks: 0",
    font=("Arial", 14))
    self.double_label.pack(pady=2)
    self.status_label = tk.Label(root,
    text="Status: Mouse outside the frame",
    font=("Arial", 14, "bold"), fg="red")
    self.status_label.pack(pady=(2, 10))
 # Event bindings
    self.frame.bind("<Motion>", self.on_motion)
    self.frame.bind("<Button-1>", self.on_left_click)
    self.frame.bind("<Double-Button-1>", self.on_double_click)
    self.frame.bind("<Enter>", self.on_enter)
    self.frame.bind("<Leave>", self.on_leave)
 def on_motion(self, event):
    self.coord_label.config(
 text=f"Position: x = {event.x}, y = {event.y}")
 def on_left_click(self, event):
    self.click_label.config(text="Click: Left Click")
 def on_double_click(self, event):
    self.double_click_count += 1
    self.click_label.config(text="Click: Double Click")
    self.double_label.config(
 text=f"Double clicks: {self.double_click_count}")
 def on_enter(self, event):
    self.status_label.config(text="Status: Mouse inside the frame",
 fg="green")
 def on_leave(self, event):
    self.status_label.config(text="Status: Mouse outside the frame",
 fg="red")
if __name__ == "__main__":
 root = tk.Tk()
 app = MouseEventTracker(root)
 root.mainloop()