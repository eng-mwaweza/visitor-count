from django.db import models

class VisitorLog(models.Model):
    session_key = models.CharField(max_length=40)  # Identifies a unique visitor session
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.session_key} - {self.timestamp.date()}"

