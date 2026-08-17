from rest_framework import serializers

from .models import Enrollment


def validate_enrollment(student, course):

    if Enrollment.objects.filter(
        student=student,
        course=course
    ).exists():

        raise serializers.ValidationError(
            "This student is already enrolled in this course."
        )