import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from pathlib import Path

root = tk.Tk()
root.title("Employee Registration System")
root.geometry("700x650")
root.minsize(550, 550)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

logo_image = None

header_frame = tk.Frame(root, bg="#263746", pady=15)
header_frame.grid(row=0, column=0, sticky="ew")

logo_path = Path(__file__).with_name("logo.png")

try:
    logo_image = tk.PhotoImage(file=str(logo_path))
    logo_image = logo_image.subsample(4, 4)
    logo_label = tk.Label(header_frame, image=logo_image, bg="#263746")
    logo_label.pack()
except tk.TclError:
    pass

title_label = tk.Label(
    header_frame,
    text="Employee Registration System",
    font=("Arial", 20, "bold"),
    bg="#263746",
    fg="white"
)
title_label.pack(pady=5)

main_frame = tk.Frame(root, padx=25, pady=15)
main_frame.grid(row=1, column=0, sticky="nsew")

main_frame.columnconfigure(0, weight=1)

form_frame = tk.LabelFrame(
    main_frame,
    text="Employee Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
form_frame.grid(row=0, column=0, sticky="ew", pady=10)

form_frame.columnconfigure(1, weight=1)

tk.Label(form_frame, text="Employee ID:", font=("Arial", 11)).grid(
    row=0, column=0, sticky="w", pady=8
)

id_entry = tk.Entry(form_frame, font=("Arial", 11))
id_entry.grid(row=0, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Full Name:", font=("Arial", 11)).grid(
    row=1, column=0, sticky="w", pady=8
)

name_entry = tk.Entry(form_frame, font=("Arial", 11))
name_entry.grid(row=1, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Email:", font=("Arial", 11)).grid(
    row=2, column=0, sticky="w", pady=8
)

email_entry = tk.Entry(form_frame, font=("Arial", 11))
email_entry.grid(row=2, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Phone:", font=("Arial", 11)).grid(
    row=3, column=0, sticky="w", pady=8
)

phone_entry = tk.Entry(form_frame, font=("Arial", 11))
phone_entry.grid(row=3, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Position:", font=("Arial", 11)).grid(
    row=4, column=0, sticky="w", pady=8
)

position_var = tk.StringVar()

position_menu = ttk.Combobox(
    form_frame,
    textvariable=position_var,
    values=["Manager", "Developer", "Designer", "Accountant", "HR Officer"],
    state="readonly",
    font=("Arial", 11)
)
position_menu.grid(row=4, column=1, sticky="ew", pady=8)

tk.Label(form_frame, text="Address:", font=("Arial", 11)).grid(
    row=5, column=0, sticky="nw", pady=8
)

address_text = tk.Text(form_frame, height=4, font=("Arial", 11))
address_text.grid(row=5, column=1, sticky="ew", pady=8)

status_frame = tk.Frame(main_frame, pady=10)
status_frame.grid(row=1, column=0, sticky="ew")

status_label = tk.Label(
    status_frame,
    text="Please enter employee information.",
    font=("Arial", 10),
    fg="blue"
)
status_label.pack(anchor="w")


def save_employee():
    employee_id = id_entry.get().strip()
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    position = position_var.get()
    address = address_text.get("1.0", tk.END).strip()

    if not employee_id or not name or not email or not phone or not position or not address:
        status_label.config(
            text="Please fill in all required fields.",
            fg="red"
        )
        return

    if "@" not in email or "." not in email:
        status_label.config(
            text="Please enter a valid email address.",
            fg="red"
        )
        return

    file_exists = os.path.exists("employees.csv")

    try:
        with open("employees.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow([
                    "Employee ID",
                    "Name",
                    "Email",
                    "Phone",
                    "Position",
                    "Address"
                ])

            writer.writerow([
                employee_id,
                name,
                email,
                phone,
                position,
                address
            ])

        status_label.config(
            text="Employee registered successfully!",
            fg="green"
        )

        messagebox.showinfo(
            "Success",
            "Employee information saved successfully."
        )

    except OSError:
        status_label.config(
            text="Error saving employee information.",
            fg="red"
        )


def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    position_var.set("")
    address_text.delete("1.0", tk.END)

    status_label.config(
        text="All fields cleared.",
        fg="blue"
    )


actions_frame = tk.Frame(main_frame, pady=15)
actions_frame.grid(row=2, column=0, sticky="ew")

tk.Button(
    actions_frame,
    text="Save",
    width=12,
    font=("Arial", 11, "bold"),
    bg="#2E8B57",
    fg="white",
    command=save_employee
).pack(side="left", padx=8)

tk.Button(
    actions_frame,
    text="Clear",
    width=12,
    font=("Arial", 11),
    command=clear_fields
).pack(side="left", padx=8)

tk.Button(
    actions_frame,
    text="Exit",
    width=12,
    font=("Arial", 11),
    bg="#B22222",
    fg="white",
    command=root.destroy
).pack(side="right", padx=8)

root.mainloop()