from rest_framework import serializers
from .models import Contact


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = [
            "id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "address",
            "company",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate_first_name(self, value):
        value = value.strip()

        if len(value) < 2:
            raise serializers.ValidationError(
                "First name must contain at least 2 characters."
            )

        if not value.replace(" ", "").isalpha():
            raise serializers.ValidationError(
                "First name should contain only alphabetic characters."
            )

        return value.title()

    def validate_last_name(self, value):
        value = value.strip()

        if len(value) < 2:
            raise serializers.ValidationError(
                "Last name must contain at least 2 characters."
            )

        if not value.replace(" ", "").isalpha():
            raise serializers.ValidationError(
                "Last name should contain only alphabetic characters."
            )

        return value.title()

    def validate_email(self, value):
        value = value.lower().strip()

        queryset = Contact.objects.filter(email=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "A contact with this email already exists."
            )

        return value

    def validate_phone(self, value):
        queryset = Contact.objects.filter(phone=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "A contact with this phone number already exists."
            )

        return value

    def validate(self, attrs):
        """
        Object-level validation.
        """
        first = attrs.get(
            "first_name",
            getattr(self.instance, "first_name", "")
        )

        last = attrs.get(
            "last_name",
            getattr(self.instance, "last_name", "")
        )

        if first.lower() == last.lower():
            raise serializers.ValidationError({
                "last_name": "First name and last name cannot be the same."
            })

        return attrs