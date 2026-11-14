import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Course Selection")
root.geometry("500x550")

courses = [
    "Advanced Programming",
    "Data Structures",
    "Database Management",
    "Computer Networks",
    "Operating Systems",
    "Software Engineering",
    "Artificial Intelligence",
    "Web Development",
    "Computer Architecture",
    "Cyber Security",
    "Machine Learning",
    "Discrete Mathematics"
]

main_frame = tk.Frame(root, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

title_label = tk.Label(
    main_frame,
    text="Course Selection",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

semester_label = tk.Label(main_frame, text="Select Semester:")
semester_label.pack(anchor="w")

semester_combo = ttk.Combobox(
    main_frame,
    values=["Semester 1", "Semester 2", "Semester 3",
            "Semester 4", "Semester 5", "Semester 6"],
    state="readonly"
)
semester_combo.pack(fill="x", pady=5)
semester_combo.current(0)

course_label = tk.Label(main_frame, text="Select Courses:")
course_label.pack(anchor="w", pady=(10, 5))

list_frame = tk.Frame(main_frame)
list_frame.pack(fill="both", expand=True)

course_listbox = tk.Listbox(
    list_frame,
    selectmode=tk.MULTIPLE,
    height=10,
    exportselection=False
)

scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=course_listbox.yview
)

course_listbox.config(yscrollcommand=scrollbar.set)

course_listbox.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

for course in courses:
    course_listbox.insert(tk.END, course)

count_label = tk.Label(
    main_frame,
    text="Selected Courses: 0",
    font=("Arial", 11)
)
count_label.pack(pady=10)


def update_count(event):
    selected = course_listbox.curselection()
    count_label.config(text=f"Selected Courses: {len(selected)}")


def show_selection():
    selected_indices = course_listbox.curselection()
    selected_courses = [
        course_listbox.get(index) for index in selected_indices
    ]

    semester = semester_combo.get()

    if not selected_courses:
        messagebox.showwarning("Warning", "Please select at least one course.")
        return

    result = f"Semester: {semester}\n\nSelected Courses:\n"

    for course in selected_courses:
        result += f"• {course}\n"

    messagebox.showinfo("Course Selection", result)


def clear_selection():
    course_listbox.selection_clear(0, tk.END)
    count_label.config(text="Selected Courses: 0")


course_listbox.bind("<<ListboxSelect>>", update_count)

button_frame = tk.Frame(main_frame)
button_frame.pack(pady=15)

show_button = tk.Button(
    button_frame,
    text="Show Selection",
    command=show_selection
)
show_button.pack(side="left", padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear Selection",
    command=clear_selection
)
clear_button.pack(side="left", padx=5)

root.mainloop()