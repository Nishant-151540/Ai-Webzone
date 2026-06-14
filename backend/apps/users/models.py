from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=150, blank=True)
    avatar = models.URLField(blank=True)
    plan = models.CharField(max_length=20, default="free")
    preferred_language = models.CharField(max_length=10, default="en")
    ai_searches_today = models.PositiveIntegerField(default=0)
    is_verified = models.BooleanField(default=False)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email
