from rest_framework import serializers


def validate_phone(value):
    """
    Validate phone number.
    """

    if not value.isdigit():
        raise serializers.ValidationError(
            "Phone number must contain only digits."
        )

    if len(value) != 10:
        raise serializers.ValidationError(
            "Phone number must be exactly 10 digits."
        )

    return value