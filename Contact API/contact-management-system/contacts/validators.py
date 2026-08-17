import re
from django.core.exceptions import ValidationError


def validate_phone(value):
    """
    Validate phone numbers:
    - Only digits
    - Length between 10 and 15
    """

    if not re.fullmatch(r"\d{10,15}", value):
        raise ValidationError(
            "Phone number must contain only digits and be between 10 and 15 digits."
        )
    