import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Contact Form")
root.geometry("600x550")
root.minsize(450, 450)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

header_frame = tk.Frame(root, bg="#263746", pady=15)
header_frame.grid(row=0, column=0, sticky="ew")

title = tk.Label(
    header_frame,
    text="Contact Us",
    font=("Arial", 22, "bold"),
    bg="#263746",
    fg="white"
)
title.pack()

main_frame = tk.Frame(root, padx=25, pady=20)
main_frame.grid(row=1, column=0, sticky="nsew")

main_frame.columnconfigure(0, weight=1)
main_frame.rowconfigure(1, weight=1)

form_frame = tk.LabelFrame(
    main_frame,
    text="Contact Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
form_frame.grid(row=0, column=0, sticky="ew", pady=10)

form_frame.columnconfigure(1, weight=1)

tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w", pady=8)

name_entry = tk.Entry(form_frame, font=("Arial", 11))
name_entry.grid(row=0, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Email:").grid(row=1, column=0, sticky="w", pady=8)

email_entry = tk.Entry(form_frame, font=("Arial", 11))
email_entry.grid(row=1, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Subject:").grid(row=2, column=0, sticky="w", pady=8)

subject_entry = tk.Entry(form_frame, font=("Arial", 11))
subject_entry.grid(row=2, column=1, sticky="ew", pady=8)

message_frame = tk.LabelFrame(
    main_frame,
    text="Message",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=10
)
message_frame.grid(row=1, column=0, sticky="nsew", pady=10)

message_frame.columnconfigure(0, weight=1)
message_frame.rowconfigure(0, weight=1)

message_text = tk.Text(message_frame, height=6, font=("Arial", 11))
message_text.grid(row=0, column=0, sticky="nsew")

status_label = tk.Label(
    main_frame,
    text="Please complete the form.",
    font=("Arial", 10),
    fg="blue"
)
status_label.grid(row=2, column=0, sticky="w", pady=5)


def send_message():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    subject = subject_entry.get().strip()
    message = message_text.get("1.0", tk.END).strip()

    if not name or not email or not subject or not message:
        status_label.config(text="Please fill in all fields.", fg="red")
        return

    if "@" not in email or "." not in email:
        status_label.config(text="Please enter a valid email.", fg="red")
        return

    status_label.config(text="Message sent successfully!", fg="green")

    messagebox.showinfo("Success", "Your message has been submitted.")


def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    message_text.delete("1.0", tk.END)

    send_button.config(state="disabled")
    status_label.config(text="Form cleared.", fg="blue")


def check_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    subject = subject_entry.get().strip()
    message = message_text.get("1.0", tk.END).strip()

    if name and email and subject and message and "@" in email and "." in email:
        send_button.config(state="normal")
        status_label.config(text="Form is ready to send.", fg="green")
    else:
        send_button.config(state="disabled")
        status_label.config(text="Please complete all fields correctly.", fg="red")


button_frame = tk.Frame(main_frame, pady=15)
button_frame.grid(row=3, column=0, sticky="ew")

tk.Button(
    button_frame,
    text="Check Form",
    width=12,
    command=check_form
).pack(side="left", padx=5)

send_button = tk.Button(
    button_frame,
    text="Send",
    width=12,
    bg="#2E8B57",
    fg="white",
    state="disabled",
    command=send_message
)
send_button.pack(side="left", padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_form
).pack(side="left", padx=5)

root.mainloop()