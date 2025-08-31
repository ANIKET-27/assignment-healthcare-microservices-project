from django.db import models
import uuid

class Doctor(models.Model):
    """
    A local cache of doctor information, populated by RabbitMQ events.
    This avoids direct service-to-service calls.
    """
    id = models.UUIDField(primary_key=True, editable=False)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return str(self.id)

class PatientDoctorMapping(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient_id = models.UUIDField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    user_id = models.IntegerField() # From X-User-ID header
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Prevent a patient from being assigned to the same doctor twice
        unique_together = ('patient_id', 'doctor')
        indexes = [
            models.Index(fields=['user_id']),
            models.Index(fields=['patient_id']),
        ]

    def __str__(self):
        return f"Patient {self.patient_id} -> Doctor {self.doctor_id}"
