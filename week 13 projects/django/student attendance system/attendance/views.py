from datetime import date

from django.shortcuts import render

from .models import AttendanceRecord, Student


def index(request):
    message = ""
    selected_date = date.today().isoformat()

    if request.method == "POST":
        action = request.POST.get("action", "")
        if action == "add_student":
            student_id = request.POST.get("student_id", "").strip()
            full_name = request.POST.get("full_name", "").strip()
            if not student_id or not full_name:
                message = "Enter both a student ID and a full name."
            elif Student.objects.filter(student_id=student_id).exists():
                message = "That student ID is already in the roster."
            else:
                Student.objects.create(student_id=student_id, full_name=full_name)
                message = f"Added {full_name}."
        elif action == "mark_attendance":
            selected_date = request.POST.get("date", selected_date)
            student_id = request.POST.get("student_id", "")
            status = request.POST.get("status", "")
            try:
                day = date.fromisoformat(selected_date)
            except ValueError:
                message = "Choose a valid date."
            else:
                student = Student.objects.filter(pk=student_id).first()
                if student is None:
                    message = "Choose a student from the roster."
                elif status not in {AttendanceRecord.PRESENT, AttendanceRecord.ABSENT}:
                    message = "Choose Present or Absent."
                else:
                    AttendanceRecord.objects.update_or_create(
                        student=student,
                        date=day,
                        defaults={"status": status},
                    )
                    message = f"Marked {student.full_name} {status.lower()} for {day.isoformat()}."
        elif action == "show_date":
            selected_date = request.POST.get("date", selected_date)

    try:
        day = date.fromisoformat(selected_date)
    except ValueError:
        day = date.today()
        selected_date = day.isoformat()
        if not message:
            message = "Choose a valid date. Showing today's attendance."

    attendance_by_student = {
        record.student_id: record.status
        for record in AttendanceRecord.objects.filter(date=day)
    }
    rows = [
        {"student": student, "status": attendance_by_student.get(student.pk, "Not marked")}
        for student in Student.objects.all()
    ]
    context = {
        "rows": rows,
        "selected_date": selected_date,
        "message": message,
        "present_count": sum(row["status"] == AttendanceRecord.PRESENT for row in rows),
        "absent_count": sum(row["status"] == AttendanceRecord.ABSENT for row in rows),
        "unmarked_count": sum(row["status"] == "Not marked" for row in rows),
    }
    return render(request, "attendance/index.html", context)
