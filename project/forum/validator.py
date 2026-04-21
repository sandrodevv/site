import re
from django.core.exceptions import ValidationError
from .models import Celebrity

class CustomPasswordValidator:
    """
    Custom password validator to ensure the password contains at least one number.
    """
    def validate(self, password, user=None):
        if not re.search(r'\d', password):
            raise ValidationError(
                "Password must contain at least one number (0-9).",
                code='password_no_number',
            )

    def get_help_text(self):
        return "Your password must contain at least one number (0-9)."
    

def validate_min_photos(photo_count: int):
    if photo_count < 1:
        raise ValidationError("You must upload at least 1 photo.")