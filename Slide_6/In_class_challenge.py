import tkinter as tk
from tkinter import messagebox

def validate_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    subject = subject_entry.get().strip()
    message = message_text.get("1.0", tk.END).strip()

    if name and email and subject and message and "@" in email:
        send_button.config(state=tk.NORMAL)
    else:
        send_button.config(state=tk.DISABLED)

def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    message_text.delete("1.0", tk.END)
    send_button.config(state=tk.DISABLED)

def send_form():
    messagebox.showinfo("Contact Form", "Message sent successfully!")

root = tk.Tk()
root.title("Contact Form")
root.geometry("600x500")
root.minsize(500, 400)

root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)

header_frame = tk.Frame(root, bg="#2c3e50", padx=10, pady=10)
header_frame.grid(row=0, column=0, sticky="ew")

logo_label = tk.Label(
    header_frame,
    text="✉ CONTACT FORM",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#2c3e50"
)
logo_label.pack()

form_frame = tk.Frame(root, padx=20, pady=20)
form_frame.grid(row=1, column=0, sticky="nsew")

form_frame.columnconfigure(1, weight=1)
form_frame.rowconfigure(3, weight=1)

tk.Label(form_frame, text="Name:").grid(
    row=0, column=0, sticky="w", padx=5, pady=8
)

name_entry = tk.Entry(form_frame)
name_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=8)

tk.Label(form_frame, text="Email:").grid(
    row=1, column=0, sticky="w", padx=5, pady=8
)

email_entry = tk.Entry(form_frame)
email_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=8)

tk.Label(form_frame, text="Subject:").grid(
    row=2, column=0, sticky="w", padx=5, pady=8
)

subject_entry = tk.Entry(form_frame)
subject_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=8)

tk.Label(form_frame, text="Message:").grid(
    row=3, column=0, sticky="nw", padx=5, pady=8
)

message_text = tk.Text(form_frame, height=8, wrap=tk.WORD)
message_text.grid(row=3, column=1, sticky="nsew", padx=5, pady=8)

button_frame = tk.Frame(root, padx=20, pady=15)
button_frame.grid(row=2, column=0, sticky="ew")

button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)
button_frame.columnconfigure(2, weight=1)

check_button = tk.Button(
    button_frame,
    text="Check Input",
    command=validate_form
)
check_button.grid(row=0, column=0, padx=5)

send_button = tk.Button(
    button_frame,
    text="Send",
    command=send_form,
    state=tk.DISABLED
)
send_button.grid(row=0, column=1, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_form
)
clear_button.grid(row=0, column=2, padx=5)

root.mainloop()
