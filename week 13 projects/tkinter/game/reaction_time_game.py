"""A small reaction-time game built with Python's Tkinter library."""

import random
import time
import tkinter as tk
from tkinter import ttk


class ReactionTimeGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Reaction Time Game")
        self.root.resizable(False, False)

        self.phase = "idle"
        self.round_id = 0
        self.signal_time = 0.0
        self.best_ms: float | None = None

        self.status = tk.StringVar(value="Press Start, then wait for the green signal.")
        self.last_result = tk.StringVar(value="Last time: --")
        self.best_result = tk.StringVar(value="Best time: --")

        frame = ttk.Frame(root, padding=22)
        frame.grid()
        ttk.Label(frame, text="REACTION TIME", font=("Segoe UI", 20, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 8)
        )
        ttk.Label(frame, textvariable=self.status, wraplength=340).grid(
            row=1, column=0, columnspan=2, pady=(0, 14)
        )
        self.start_button = ttk.Button(frame, text="Start", command=self.start_round)
        self.start_button.grid(row=2, column=0, sticky="ew", padx=(0, 5))
        self.click_button = tk.Button(
            frame,
            text="Wait for green...",
            width=22,
            height=4,
            state="disabled",
            command=self.on_click,
            bg="#d9dee7",
            activebackground="#2ca66f",
            font=("Segoe UI", 12, "bold"),
        )
        self.click_button.grid(row=2, column=1, sticky="ew", padx=(5, 0))
        ttk.Label(frame, textvariable=self.last_result).grid(
            row=3, column=0, pady=(15, 0), sticky="w"
        )
        ttk.Label(frame, textvariable=self.best_result).grid(
            row=3, column=1, pady=(15, 0), sticky="e"
        )

    def start_round(self) -> None:
        self.round_id += 1
        current_round = self.round_id
        self.phase = "waiting"
        self.status.set("Wait for the green signal. Clicking early restarts the round.")
        self.click_button.configure(
            state="normal", text="Wait...", bg="#d9dee7", activebackground="#d9dee7"
        )
        self.start_button.configure(state="disabled")
        delay_ms = random.randint(1800, 4200)
        self.root.after(delay_ms, lambda: self.show_signal(current_round))

    def show_signal(self, current_round: int) -> None:
        if current_round != self.round_id or self.phase != "waiting":
            return
        self.phase = "ready"
        self.signal_time = time.perf_counter()
        self.status.set("CLICK NOW!")
        self.click_button.configure(
            text="CLICK!", bg="#25a56a", activebackground="#49cb87"
        )

    def on_click(self) -> None:
        if self.phase == "waiting":
            self.round_id += 1
            self.phase = "idle"
            self.status.set("Too soon! Press Start to try again.")
            self.click_button.configure(state="disabled", text="Wait for green...", bg="#d9dee7")
            self.start_button.configure(state="normal")
            return

        if self.phase != "ready":
            return

        elapsed_ms = (time.perf_counter() - self.signal_time) * 1000
        self.phase = "idle"
        self.last_result.set(f"Last time: {elapsed_ms:.0f} ms")
        if self.best_ms is None or elapsed_ms < self.best_ms:
            self.best_ms = elapsed_ms
            self.best_result.set(f"Best time: {elapsed_ms:.0f} ms")
        self.status.set("Nice! Press Start for another round.")
        self.click_button.configure(state="disabled", text="Wait for green...", bg="#d9dee7")
        self.start_button.configure(state="normal")


def main() -> None:
    root = tk.Tk()
    ReactionTimeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
