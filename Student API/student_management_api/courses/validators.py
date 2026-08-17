from rest_framework import serializers


def validate_credits(value):

    if value <= 0:
        raise serializers.ValidationError(
            "Credits must be greater than 0."
        )

    return value