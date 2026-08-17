from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "course_name",
        "course_code",
        "credits",
        "semester",
    )

    search_fields = (
        "course_name",
        "course_code",
    )

    list_filter = (
        "semester",
    )