import tkinter as tk
class KeyboardEventViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Practical Lab 2 - Keyboard Event Viewer")
        self.root.geometry("620x420")
        tk.Label(root, text="Press any key (Esc = clear, Ctrl+S = save)",
        font=("Arial", 12)).pack(pady=(15, 5))
        # Label that displays the last key pressed
        self.key_label = tk.Label(root, text="Last key: -",
        font=("Arial", 20, "bold"))
        self.key_label.pack(pady=5)
        # Label that displays event.keysym and event.char
        self.detail_label = tk.Label(root, text="keysym: - char: -",
        font=("Arial", 14))
        self.detail_label.pack(pady=5)
        # Label that shows where the key event came from
        self.source_label = tk.Label(root, text="Source: -",
        font=("Arial", 14))
        self.source_label.pack(pady=5)
        # Status label (used for the 'Saved' message)
        self.status_label = tk.Label(root, text="Status: Ready",
        font=("Arial", 14), fg="blue")
        self.status_label.pack(pady=10)
        # Entry widget: click it to give it keyboard focus and compare
        tk.Label(root, text="Entry (click inside it to give it focus):",
        font=("Arial", 12)).pack(pady=(15, 5))
        self.entry = tk.Entry(root, font=("Arial", 14), width=30)
        self.entry.pack()
        # Bindings on the root window.
        # Events from the Entry also reach the root window, so these
        # handlers run whether the focus is on the window or on the Entry.
        # Tkinter calls only the MOST SPECIFIC binding, so Escape and
        # Ctrl+S will not trigger the general <KeyPress> handler.
        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<Escape>", self.on_escape)
        self.root.bind("<Control-s>", self.on_save)
        self.root.bind("<Control-S>", self.on_save)
    def on_key_press(self, event):
        if event.widget == self.entry:
            source = "Entry widget (has focus)"
        else:
            source = "Root window"
        self.key_label.config(text=f"Last key: {event.keysym}")
        self.detail_label.config(
        text=f"keysym: {event.keysym} char: {event.char!r}")
        self.source_label.config(text=f"Source: {source}")
        self.status_label.config(text="Status: Ready", fg="blue")
    def on_escape(self, event):
        self.key_label.config(text="Last key: -")
        self.detail_label.config(text="keysym: - char: -")
        self.source_label.config(text="Source: -")
        self.status_label.config(text="Status: Display cleared", fg="blue")
    def on_save(self, event):
        self.status_label.config(text="Status: Saved", fg="green")
if __name__ == "__main__":
 root = tk.Tk()
 app = KeyboardEventViewer(root)
 root.mainloop()