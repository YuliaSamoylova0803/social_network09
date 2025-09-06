from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from .validators import validate_password_strength, validate_email_domain, validate_age_18


class User(AbstractUser):
    phone = models.CharField(max_length=15, unique=True)
    date_of_birth = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

    @property
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day)
        )

    def clean(self):
        super().clean()
        validate_age_18(self.date_of_birth)

        if self.email:
            validate_email_domain(self.email)

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
