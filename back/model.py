# core/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('passenger', 'Passenger'),
        ('officer', 'Peace Officer'),
        ('maintenance', 'Maintenance'),
        ('manager', 'Manager'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

class Report(models.Model):
    REPORT_TYPE = (
        ('accessibility', 'Accessibility'),
        ('safety', 'Safety'),
        ('maintenance', 'Maintenance'),
    )
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    )

    reporter = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    type = models.CharField(max_length=20, choices=REPORT_TYPE)
    description = models.TextField()
    severity = models.CharField(max_length=10, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    counter = models.PositiveIntegerField(default=1)
    cluster_id = models.CharField(max_length=50, blank=True, null=True)
