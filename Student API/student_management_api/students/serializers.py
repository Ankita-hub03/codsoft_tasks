from rest_framework import serializers

from .models import Student
from .validators import validate_phone


class StudentSerializer(serializers.ModelSerializer):

    phone = serializers.CharField(
        validators=[validate_phone]
    )

    class Meta:
        model = Student
        fields = "__all__"