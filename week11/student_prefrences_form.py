import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Preferences Form")
root.geometry("550x750")

main_frame = tk.Frame(root, padx=20, pady=15)
main_frame.pack(fill="both", expand=True)

title = tk.Label(
    main_frame,
    text="Student Preferences Form",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# Student Information
info_frame = tk.LabelFrame(main_frame, text="Student Information", padx=10, pady=10)
info_frame.pack(fill="x", pady=5)

tk.Label(info_frame, text="Student Name:").pack(anchor="w")
name_entry = tk.Entry(info_frame)
name_entry.pack(fill="x", pady=5)

tk.Label(info_frame, text="Department:").pack(anchor="w")
department_combo = ttk.Combobox(
    info_frame,
    values=["Computer Science", "Information Technology",
            "Software Engineering", "Information Systems"],
    state="readonly"
)
department_combo.pack(fill="x", pady=5)

# Study Mode
mode_frame = tk.LabelFrame(main_frame, text="Study Mode", padx=10, pady=10)
mode_frame.pack(fill="x", pady=5)

study_mode = tk.StringVar(value="On-campus")

tk.Radiobutton(
    mode_frame, text="On-campus",
    variable=study_mode, value="On-campus"
).pack(anchor="w")

tk.Radiobutton(
    mode_frame, text="Online",
    variable=study_mode, value="Online"
).pack(anchor="w")

tk.Radiobutton(
    mode_frame, text="Hybrid",
    variable=study_mode, value="Hybrid"
).pack(anchor="w")

# Communication Preferences
communication_frame = tk.LabelFrame(
    main_frame, text="Communication Preferences", padx=10, pady=10
)
communication_frame.pack(fill="x", pady=5)

email_var = tk.BooleanVar()
sms_var = tk.BooleanVar()
phone_var = tk.BooleanVar()

tk.Checkbutton(
    communication_frame, text="Email",
    variable=email_var
).pack(side="left", padx=10)

tk.Checkbutton(
    communication_frame, text="SMS",
    variable=sms_var
).pack(side="left", padx=10)

tk.Checkbutton(
    communication_frame, text="Phone",
    variable=phone_var
).pack(side="left", padx=10)

# Programming Experience
experience_frame = tk.LabelFrame(
    main_frame, text="Programming Experience", padx=10, pady=10
)
experience_frame.pack(fill="x", pady=5)

experience_value = tk.IntVar(value=1)

experience_scale = tk.Scale(
    experience_frame,
    from_=1,
    to=10,
    orient="horizontal",
    variable=experience_value,
    label="Experience Level (1-10)"
)
experience_scale.pack(fill="x")

# Programming Skills
skills_frame = tk.LabelFrame(
    main_frame, text="Programming Skills", padx=10, pady=10
)
skills_frame.pack(fill="both", expand=True, pady=5)

skills_listbox = tk.Listbox(
    skills_frame,
    selectmode=tk.MULTIPLE,
    height=5,
    exportselection=False
)

skills = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "HTML/CSS",
    "SQL",
    "PHP",
    "C#"
]

for skill in skills:
    skills_listbox.insert(tk.END, skill)

skills_listbox.pack(fill="both", expand=True)


def submit_form():
    name = name_entry.get().strip()
    department = department_combo.get()

    if not name:
        messagebox.showwarning("Validation Error", "Please enter your name.")
        name_entry.focus()
        return

    if not department:
        messagebox.showwarning("Validation Error", "Please select a department.")
        return

    selected_skills = [
        skills_listbox.get(index)
        for index in skills_listbox.curselection()
    ]

    communication = []

    if email_var.get():
        communication.append("Email")

    if sms_var.get():
        communication.append("SMS")

    if phone_var.get():
        communication.append("Phone")

    if not selected_skills:
        messagebox.showwarning(
            "Validation Error",
            "Please select at least one programming skill."
        )
        return

    if not communication:
        messagebox.showwarning(
            "Validation Error",
            "Please select at least one communication preference."
        )
        return

    summary = (
        f"Student Name: {name}\n"
        f"Department: {department}\n"
        f"Study Mode: {study_mode.get()}\n"
        f"Communication: {', '.join(communication)}\n"
        f"Programming Experience: {experience_value.get()}/10\n"
        f"Programming Skills: {', '.join(selected_skills)}"
    )

    messagebox.showinfo("Student Preferences Summary", summary)


def reset_form():
    name_entry.delete(0, tk.END)
    department_combo.set("")
    study_mode.set("On-campus")

    email_var.set(False)
    sms_var.set(False)
    phone_var.set(False)

    experience_value.set(1)
    skills_listbox.selection_clear(0, tk.END)


# Buttons
button_frame = tk.Frame(main_frame)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Submit",
    width=15,
    command=submit_form
).pack(side="left", padx=10)

tk.Button(
    button_frame,
    text="Reset",
    width=15,
    command=reset_form
).pack(side="left", padx=10)

root.mainloop()