"""A desktop student roster and daily attendance tool using Tkinter."""

import csv
from datetime import date
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk


DATA_DIR = Path(__file__).resolve().parent
STUDENTS_FILE = DATA_DIR / "students.csv"
ATTENDANCE_FILE = DATA_DIR / "attendance.csv"


class AttendanceApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Student Attendance System")
        self.root.geometry("720x500")
        self.students: dict[str, str] = {}
        self.attendance: dict[tuple[str, str], str] = {}
        self.date_var = tk.StringVar(value=date.today().isoformat())
        self._load_data()
        self._build_screen()
        self.refresh_rows()

    def _build_screen(self) -> None:
        outer = ttk.Frame(self.root, padding=16)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="STUDENT ATTENDANCE", font=("Segoe UI", 18, "bold")).pack(
            anchor="w", pady=(0, 12)
        )

        add_box = ttk.LabelFrame(outer, text="Add a student", padding=10)
        add_box.pack(fill="x", pady=(0, 12))
        ttk.Label(add_box, text="Student ID").grid(row=0, column=0, sticky="w")
        ttk.Label(add_box, text="Full name").grid(row=0, column=1, sticky="w")
        self.id_entry = ttk.Entry(add_box, width=20)
        self.id_entry.grid(row=1, column=0, padx=(0, 8), pady=(3, 0), sticky="ew")
        self.name_entry = ttk.Entry(add_box, width=34)
        self.name_entry.grid(row=1, column=1, padx=(0, 8), pady=(3, 0), sticky="ew")
        ttk.Button(add_box, text="Add student", command=self.add_student).grid(
            row=1, column=2, pady=(3, 0)
        )
        add_box.columnconfigure(1, weight=1)

        date_row = ttk.Frame(outer)
        date_row.pack(fill="x", pady=(0, 8))
        ttk.Label(date_row, text="Attendance date (YYYY-MM-DD):").pack(side="left")
        ttk.Entry(date_row, textvariable=self.date_var, width=14).pack(side="left", padx=8)
        ttk.Button(date_row, text="Show date", command=self.refresh_rows).pack(side="left")

        columns = ("student_id", "name", "status")
        self.table = ttk.Treeview(outer, columns=columns, show="headings", height=12)
        self.table.heading("student_id", text="Student ID")
        self.table.heading("name", text="Student name")
        self.table.heading("status", text="Attendance")
        self.table.column("student_id", width=130, anchor="center")
        self.table.column("name", width=360)
        self.table.column("status", width=140, anchor="center")
        self.table.pack(fill="both", expand=True)

        buttons = ttk.Frame(outer)
        buttons.pack(fill="x", pady=(10, 0))
        ttk.Button(buttons, text="Mark Present", command=lambda: self.mark("Present")).pack(
            side="left", padx=(0, 8)
        )
        ttk.Button(buttons, text="Mark Absent", command=lambda: self.mark("Absent")).pack(
            side="left"
        )
        self.summary = tk.StringVar(value="No attendance marked for this date.")
        ttk.Label(buttons, textvariable=self.summary).pack(side="right")

    def _load_data(self) -> None:
        if STUDENTS_FILE.exists():
            with STUDENTS_FILE.open("r", newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    student_id = row.get("student_id", "").strip()
                    name = row.get("name", "").strip()
                    if student_id and name:
                        self.students[student_id] = name

        if ATTENDANCE_FILE.exists():
            with ATTENDANCE_FILE.open("r", newline="", encoding="utf-8") as file:
                for row in csv.DictReader(file):
                    key = (row.get("date", ""), row.get("student_id", ""))
                    status = row.get("status", "")
                    if key[0] and key[1] and status in {"Present", "Absent"}:
                        self.attendance[key] = status

    def _save_students(self) -> None:
        with STUDENTS_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=("student_id", "name"))
            writer.writeheader()
            for student_id, name in sorted(self.students.items()):
                writer.writerow({"student_id": student_id, "name": name})

    def _save_attendance(self) -> None:
        with ATTENDANCE_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=("date", "student_id", "status"))
            writer.writeheader()
            for (day, student_id), status in sorted(self.attendance.items()):
                writer.writerow({"date": day, "student_id": student_id, "status": status})

    def add_student(self) -> None:
        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()
        if not student_id or not name:
            messagebox.showerror("Missing information", "Enter both a student ID and a name.")
            return
        if student_id in self.students:
            messagebox.showerror("Duplicate ID", "That student ID is already in the roster.")
            return
        self.students[student_id] = name
        self._save_students()
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.refresh_rows()

    def _selected_date(self) -> str | None:
        value = self.date_var.get().strip()
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            messagebox.showerror("Invalid date", "Use a date in YYYY-MM-DD format.")
            return None

    def refresh_rows(self) -> None:
        selected_date = self._selected_date()
        if selected_date is None:
            return
        for row_id in self.table.get_children():
            self.table.delete(row_id)
        present = absent = unmarked = 0
        for student_id, name in sorted(self.students.items(), key=lambda item: item[1].casefold()):
            status = self.attendance.get((selected_date, student_id), "Not marked")
            present += status == "Present"
            absent += status == "Absent"
            unmarked += status == "Not marked"
            self.table.insert("", "end", iid=student_id, values=(student_id, name, status))
        self.summary.set(f"Present: {present}   Absent: {absent}   Not marked: {unmarked}")

    def mark(self, status: str) -> None:
        selection = self.table.selection()
        selected_date = self._selected_date()
        if selected_date is None:
            return
        if not selection:
            messagebox.showinfo("Select a student", "Choose a student row first.")
            return
        student_id = selection[0]
        self.attendance[(selected_date, student_id)] = status
        self._save_attendance()
        self.refresh_rows()
        self.table.selection_set(student_id)


def main() -> None:
    root = tk.Tk()
    AttendanceApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
