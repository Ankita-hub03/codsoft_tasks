from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):

    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'

    class Category(models.TextChoices):
        PERSONAL = 'PERSONAL', 'Personal'
        WORK = 'WORK', 'Work'
        STUDY = 'STUDY', 'Study'
        SHOPPING = 'SHOPPING', 'Shopping'
        HEALTH = 'HEALTH', 'Health'
        OTHER = 'OTHER', 'Other'

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    title = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    status = models.BooleanField(
        default=False
    )

    priority = models.CharField(
        max_length=10,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER
    )

    due_date = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title