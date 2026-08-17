from django.contrib import admin

from .models import Enrollment


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "student",
        "course",
        "grade",
        "enrollment_date",
    )

    search_fields = (
        "student__first_name",
        "student__last_name",
        "course__course_name",
    )

    list_filter = (
        "enrollment_date",
    )