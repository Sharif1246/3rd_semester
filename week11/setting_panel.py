import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Settings Panel")
root.geometry("500x600")

# Main Frame
main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Title
title = tk.Label(
    main_frame,
    text="Settings Panel",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)


# Notification Settings
notification_frame = tk.LabelFrame(
    main_frame,
    text="Notifications",
    padx=10,
    pady=10
)
notification_frame.pack(fill="x", pady=10)

email_var = tk.BooleanVar(value=False)
sms_var = tk.BooleanVar(value=False)
desktop_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    notification_frame,
    text="Email Notifications",
    variable=email_var
).pack(anchor="w")

tk.Checkbutton(
    notification_frame,
    text="SMS Notifications",
    variable=sms_var
).pack(anchor="w")

tk.Checkbutton(
    notification_frame,
    text="Desktop Notifications",
    variable=desktop_var
).pack(anchor="w")


# Theme Settings
theme_frame = tk.LabelFrame(
    main_frame,
    text="Theme",
    padx=10,
    pady=10
)
theme_frame.pack(fill="x", pady=10)

theme_var = tk.StringVar(value="System")

themes = ["Light", "Dark", "System"]

for theme in themes:
    tk.Radiobutton(
        theme_frame,
        text=theme,
        variable=theme_var,
        value=theme
    ).pack(anchor="w")


# Volume Settings
volume_frame = tk.LabelFrame(
    main_frame,
    text="Notification Volume",
    padx=10,
    pady=10
)
volume_frame.pack(fill="x", pady=10)

volume_var = tk.IntVar(value=50)

volume_scale = tk.Scale(
    volume_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_var
)
volume_scale.pack(fill="x")


# Language Settings
language_frame = tk.LabelFrame(
    main_frame,
    text="Language",
    padx=10,
    pady=10
)
language_frame.pack(fill="x", pady=10)

language_var = tk.StringVar(value="English")

language_box = ttk.Combobox(
    language_frame,
    textvariable=language_var,
    values=["English", "Dari", "Pashto", "French", "German"],
    state="readonly"
)
language_box.pack(fill="x")


# Summary Area
summary_frame = tk.LabelFrame(
    main_frame,
    text="Settings Summary",
    padx=10,
    pady=10
)
summary_frame.pack(fill="x", pady=10)

summary_text = tk.Text(
    summary_frame,
    height=6,
    width=40
)
summary_text.pack()


# Save Function
def save_settings():

    summary_text.delete("1.0", tk.END)

    notifications = []

    if email_var.get():
        notifications.append("Email")

    if sms_var.get():
        notifications.append("SMS")

    if desktop_var.get():
        notifications.append("Desktop")

    if not notifications:
        notifications.append("None")

    summary = f"""
Notifications: {", ".join(notifications)}

Theme: {theme_var.get()}

Volume: {volume_var.get()}%

Language: {language_var.get()}
"""

    summary_text.insert(tk.END, summary)


# Reset Function
def reset_settings():

    email_var.set(False)
    sms_var.set(False)
    desktop_var.set(False)

    theme_var.set("System")

    volume_var.set(50)

    language_var.set("English")

    summary_text.delete("1.0", tk.END)


# Buttons Frame
buttons_frame = tk.Frame(main_frame)
buttons_frame.pack(pady=10)

tk.Button(
    buttons_frame,
    text="Save",
    width=12,
    command=save_settings,
    bg="green",
    fg="white"
).grid(row=0, column=0, padx=10)

tk.Button(
    buttons_frame,
    text="Reset",
    width=12,
    command=reset_settings,
    bg="red",
    fg="white"
).grid(row=0, column=1, padx=10)


root.mainloop()