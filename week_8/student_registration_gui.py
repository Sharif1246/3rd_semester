import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Student Registration System")
root.geometry("700x650")
root.minsize(550, 550)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

header = tk.Frame(root, bg="#263746", pady=15)
header.grid(row=0, column=0, sticky="ew")

title = tk.Label(header, text="Student Registration System",
                 font=("Arial", 20, "bold"),
                 bg="#263746", fg="white")
title.pack()

main_frame = tk.Frame(root, padx=20, pady=15)
main_frame.grid(row=1, column=0, sticky="nsew")

main_frame.columnconfigure(0, weight=1)

personal_frame = tk.LabelFrame(main_frame, text="Personal Information",
                               font=("Arial", 12, "bold"), padx=10, pady=10)
personal_frame.grid(row=0, column=0, sticky="ew", pady=8)

personal_frame.columnconfigure(1, weight=1)

tk.Label(personal_frame, text="Student ID:").grid(row=0, column=0, sticky="w", pady=5)
id_entry = tk.Entry(personal_frame)
id_entry.grid(row=0, column=1, sticky="ew", pady=5)

tk.Label(personal_frame, text="Full Name:").grid(row=1, column=0, sticky="w", pady=5)
name_entry = tk.Entry(personal_frame)
name_entry.grid(row=1, column=1, sticky="ew", pady=5)

tk.Label(personal_frame, text="Email:").grid(row=2, column=0, sticky="w", pady=5)
email_entry = tk.Entry(personal_frame)
email_entry.grid(row=2, column=1, sticky="ew", pady=5)

tk.Label(personal_frame, text="Phone:").grid(row=3, column=0, sticky="w", pady=5)
phone_entry = tk.Entry(personal_frame)
phone_entry.grid(row=3, column=1, sticky="ew", pady=5)

academic_frame = tk.LabelFrame(main_frame, text="Academic Information",
                               font=("Arial", 12, "bold"), padx=10, pady=10)
academic_frame.grid(row=1, column=0, sticky="ew", pady=8)

academic_frame.columnconfigure(1, weight=1)

tk.Label(academic_frame, text="Department:").grid(row=0, column=0, sticky="w", pady=5)

department_var = tk.StringVar()
department_menu = tk.OptionMenu(
    academic_frame, department_var,
    "Computer Science", "Information Systems", "Engineering", "Mathematics"
)
department_menu.grid(row=0, column=1, sticky="ew", pady=5)

tk.Label(academic_frame, text="Semester:").grid(row=1, column=0, sticky="w", pady=5)

semester_var = tk.StringVar()
semester_menu = tk.OptionMenu(
    academic_frame, semester_var,
    "1", "2", "3", "4", "5", "6", "7", "8"
)
semester_menu.grid(row=1, column=1, sticky="ew", pady=5)

notes_frame = tk.LabelFrame(main_frame, text="Additional Notes",
                            font=("Arial", 12, "bold"), padx=10, pady=10)
notes_frame.grid(row=2, column=0, sticky="ew", pady=8)

notes_frame.columnconfigure(0, weight=1)

notes_text = tk.Text(notes_frame, height=4, font=("Arial", 10))
notes_text.grid(row=0, column=0, sticky="ew")

status_label = tk.Label(main_frame, text="Please enter student information.",
                        font=("Arial", 10), fg="blue")
status_label.grid(row=3, column=0, sticky="w", pady=10)


def save_data():
    student_id = id_entry.get().strip()
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    department = department_var.get()
    semester = semester_var.get()
    notes = notes_text.get("1.0", tk.END).strip()

    if not student_id or not name or not email or not phone or not department or not semester:
        status_label.config(text="Please fill in all required fields.", fg="red")
        return

    if "@" not in email or "." not in email:
        status_label.config(text="Please enter a valid email.", fg="red")
        return

    try:
        with open("students.txt", "a") as file:
            file.write(
                f"ID: {student_id}\n"
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Phone: {phone}\n"
                f"Department: {department}\n"
                f"Semester: {semester}\n"
                f"Notes: {notes}\n"
                f"{'-' * 40}\n"
            )

        status_label.config(text="Student registered successfully!", fg="green")
        messagebox.showinfo("Success", "Student information saved successfully.")

    except OSError:
        status_label.config(text="Error saving student information.", fg="red")


def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    department_var.set("")
    semester_var.set("")
    notes_text.delete("1.0", tk.END)
    status_label.config(text="All fields cleared.", fg="blue")


action_frame = tk.Frame(main_frame, pady=10)
action_frame.grid(row=4, column=0, sticky="ew")

tk.Button(action_frame, text="Save", width=12,
          bg="#2E8B57", fg="white",
          command=save_data).pack(side="left", padx=5)

tk.Button(action_frame, text="Clear", width=12,
          command=clear_fields).pack(side="left", padx=5)

tk.Button(action_frame, text="Exit", width=12,
          bg="#B22222", fg="white",
          command=root.destroy).pack(side="right", padx=5)

root.mainloop()