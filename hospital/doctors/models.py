from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    specialization = models.CharField(max_length=100, null=True, blank=True)

    # ✅ FIXED: avoid migration issues
    phone = models.CharField(max_length=15, null=True, blank=True)

    experience_years = models.IntegerField(default=0)

    available_from = models.TimeField(null=True, blank=True)
    available_to = models.TimeField(null=True, blank=True)

    def __str__(self):
        return self.user.username