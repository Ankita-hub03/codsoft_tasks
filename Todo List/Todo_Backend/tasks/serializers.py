from rest_framework import serializers
from django.utils import timezone

from .models import Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task

        fields = [
            'id',
            'title',
            'description',
            'status',
            'priority',
            'category',
            'due_date',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate_title(self, value):

        value = value.strip()

        if len(value) < 3:
            raise serializers.ValidationError(
                "Title must contain at least 3 characters."
            )

        return value

    def validate_description(self, value):

        if value and len(value.strip()) > 1000:
            raise serializers.ValidationError(
                "Description cannot exceed 1000 characters."
            )

        return value

    def validate_due_date(self, value):

        if value and value < timezone.now():
            raise serializers.ValidationError(
                "Due date cannot be in the past."
            )

        return value