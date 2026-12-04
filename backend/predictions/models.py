from django.conf import settings
from django.db import models


class Symptom(models.Model):
    name = models.CharField(max_length=100, unique=True)
    feature_key = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_emergency = models.BooleanField(default=False)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class Condition(models.Model):
    URGENCY_CHOICES = [
        ("low", "Low - Self-care and monitoring"),
        ("moderate", "Moderate - Consult a clinic or GP"),
        ("high", "High - Seek urgent medical attention"),
    ]

    name = models.CharField(max_length=150, unique=True)
    overview = models.TextField()
    precautions = models.TextField()
    urgency = models.CharField(max_length=20, choices=URGENCY_CHOICES, default="low")
    symptoms = models.ManyToManyField(Symptom, related_name="conditions")

    def __str__(self) -> str:
        return f"{self.name} ({self.urgency})"


class SymptomAssessment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="assessments",
    )
    symptoms = models.ManyToManyField(Symptom, related_name="assessments")
    predicted_condition = models.ForeignKey(
        Condition,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assessments",
    )
    confidence_score = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        result = self.predicted_condition.name if self.predicted_condition else "Unclassified"
        return f"{self.user.username} -> {result}"