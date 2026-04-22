from rest_framework import serializers
from .models import Prescription


class PrescriptionSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.user.username', read_only=True)
    doctor_name = serializers.CharField(source='doctor.user.username', read_only=True)

    class Meta:
        model = Prescription
        fields = [
            'id',
            'appointment',
            'patient',
            'doctor',
            'patient_name',
            'doctor_name',
            'symptoms',
            'diagnosis',
            'medicines',
            'advice',
            'created_at'
        ]