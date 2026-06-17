from django.db import models
from django.contrib.auth.models import User

# Incident model represents cybersecurity incidents in the system.

class Incident(models.Model):
# Severity choices control how serious an incident is.

    SEVERITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
        ("critical", "Critical"),
    ]
    # Status choices track the progress of an incident.
    STATUS_CHOICES = [
        ("open", "Open"),
        ("investigating", "Investigating"),
        ("resolved", "Resolved"),
        ("closed", "Closed"),
    ]
    # Short title of the incident.
    title = models.CharField(max_length=200)
    
    # Detailed explanation of the incident.
    description = models.TextField()
    
    # Severity level selected from predefined options.
    severity = models.CharField(
    max_length=20,
    choices=SEVERITY_CHOICES
    )
    
    # Current workflow status of the incident.
    status = models.CharField(
    max_length=20,
    choices=STATUS_CHOICES,
    default="open"
    )
    
    # User who reported the incident.
    reported_by = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name="reported_incidents"
    )
    
    # Analyst assigned to work on the incident.
    assigned_to = models.ForeignKey(
    User,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="assigned_incidents"
    )
    
    # Automatically records when the incident was created.
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Automatically updates whenever the incident is changed.
    updated_at = models.DateTimeField(auto_now=True)
    
    # Human-readable name shown in admin and shell.
    def __str__(self):
        return self.title
