from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

class User(AbstractUser):
    ROLE_CHOICES = (
        ("manager", "manager"),
        ("agent", "agent"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="agent")

class Lead(models.Model):
    STATUS_CHOICES = (
        ("new", "new"),
        ("contacted", "contacted"),
        ("qualified", "qualified"),
        ("lost", "lost"),
    )
    name = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="leads")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Contact(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="contacts")
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Note(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="notes")
    content = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Reminder(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="reminders")
    reminder_text = models.CharField(max_length=255)
    remind_at = models.DateTimeField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

class Correspondence(models.Model):
    TYPE_CHOICES = (
        ("email", "email"),
        ("call", "call"),
        ("meeting", "meeting"),
    )
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name="correspondences")
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    summary = models.TextField()
    date = models.DateField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)

class AuditLog(models.Model):
    entity_type = models.CharField(max_length=50)
    entity_id = models.IntegerField()
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    changes = models.JSONField()
    changed_at = models.DateTimeField(auto_now_add=True)
