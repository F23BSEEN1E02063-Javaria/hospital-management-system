from django.db import models
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment


class Prescription(models.Model):
    # 🔥 FIX: OneToOneField → ForeignKey
    appointment = models.ForeignKey(
        Appointment,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )

    symptoms = models.TextField()
    diagnosis = models.TextField()
    medicines = models.TextField()
    advice = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.user.username} - {self.doctor.user.username} ({self.appointment.id})"