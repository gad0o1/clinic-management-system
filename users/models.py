from django.contrib.auth.models import AbstractUser
from django.db import models


class Clinic(models.Model):
    name = models.CharField(max_length=255, unique=True)
    def __str__(self):
        return self.name


class User(AbstractUser):
    ROLE_CHOICES = [
        ("doctor", "Doctor"),
        ("receptionist", "Receptionist"),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, blank=True, null=True)
    clinic = models.ForeignKey(
        Clinic,
        on_delete=models.CASCADE,
        related_name="users",
        blank=True,
        null=True,
    )
