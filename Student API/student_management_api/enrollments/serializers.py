from rest_framework import serializers

from .models import Enrollment
from .validators import validate_enrollment


class EnrollmentSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source="student.__str__",
        read_only=True
    )

    course_name = serializers.CharField(
        source="course.course_name",
        read_only=True
    )

    class Meta:
        model = Enrollment
        fields = [
            "id",
            "student",
            "student_name",
            "course",
            "course_name",
            "enrollment_date",
            "grade",
        ]

    def validate(self, data):

        validate_enrollment(
            data["student"],
            data["course"]
        )

        return data