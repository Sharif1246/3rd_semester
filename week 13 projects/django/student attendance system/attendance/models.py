from django.db import models
from django.utils import timezone


class Student(models.Model):
    student_id = models.CharField(max_length=30, unique=True)
    full_name = models.CharField(max_length=120)

    class Meta:
        ordering = ["full_name", "student_id"]

    def __str__(self) -> str:
        return f"{self.student_id} - {self.full_name}"


class AttendanceRecord(models.Model):
    PRESENT = "Present"
    ABSENT = "Absent"
    STATUS_CHOICES = [(PRESENT, "Present"), (ABSENT, "Absent")]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="attendance")
    date = models.DateField(default=timezone.localdate)
    status = models.CharField(max_length=7, choices=STATUS_CHOICES)

    class Meta:
        ordering = ["student__full_name"]
        constraints = [
            models.UniqueConstraint(fields=["student", "date"], name="one_attendance_per_student_day")
        ]

    def __str__(self) -> str:
        return f"{self.student} - {self.date}: {self.status}"
