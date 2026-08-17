from django.db import models


class Course(models.Model):
    course_name = models.CharField(max_length=100)

    course_code = models.CharField(
        max_length=20,
        unique=True
    )

    credits = models.PositiveIntegerField()

    semester = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.course_code} - {self.course_name}"