from rest_framework import serializers

from .models import Course
from .validators import validate_credits


class CourseSerializer(serializers.ModelSerializer):

    credits = serializers.IntegerField(
        validators=[validate_credits]
    )

    class Meta:
        model = Course
        fields = "__all__"