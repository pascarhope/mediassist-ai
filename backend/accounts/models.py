from django.conf import settings
from django.db import models


class PatientProfile(models.Model):
    SEX_CHOICES = [
        ("female", "Female"),
        ("male", "Male"),
        ("other", "Other / Prefer not to say"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    date_of_birth = models.DateField(null=True, blank=True)
    biological_sex = models.CharField(max_length=20, choices=SEX_CHOICES, blank=True)
    allergies = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Profile: {self.user.username}"