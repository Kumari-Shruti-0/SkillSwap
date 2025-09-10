from django.db import models
from django.contrib.auth.models import User

class Browseskills(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    MODE_CHOICES = [
        ('Online', 'Online'),
        ('Offline', 'Offline'),
        ('Hybrid', 'Hybrid'),
    ]

    skills_title = models.CharField(max_length=200)
    skills_description = models.TextField()
    skills_location = models.CharField(max_length=200, blank=True)
    skills_mode = models.CharField(max_length=10, choices=MODE_CHOICES, default='Online')
    skills_timing = models.CharField(max_length=100, blank=True)
    skills_requirements = models.TextField(blank=True)

    