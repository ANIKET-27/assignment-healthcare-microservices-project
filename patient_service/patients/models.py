from django.db import models
import uuid

class Patient(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # This stores the user ID from the auth_service
    user_id = models.IntegerField()
    name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Add an index on user_id for faster lookups
        indexes = [
            models.Index(fields=['user_id']),
        ]

    def __str__(self):
        return self.name
