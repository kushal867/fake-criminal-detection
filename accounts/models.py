from django.db import models

class BankAccountApplication(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    nagrita_number = models.CharField(max_length=50)
    address = models.TextField()
    is_criminal = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"

class DetectionLog(models.Model):
    event_type = models.CharField(max_length=100)
    payload = models.JSONField()
    detected_at = models.DateTimeField(auto_now_add=True)
    is_alert = models.BooleanField(default=False)

    def __str__(self):
        return f"Detection Log: {self.event_type} at {self.detected_at}"
