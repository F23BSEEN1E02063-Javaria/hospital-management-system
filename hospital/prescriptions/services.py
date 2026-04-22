from .models import Prescription


def create_prescription(appointment, data):
    return Prescription.objects.create(
        appointment=appointment,
        patient=appointment.patient,
        doctor=appointment.doctor,
        symptoms=data['symptoms'],
        diagnosis=data['diagnosis'],
        medicines=data['medicines'],
        advice=data.get('advice', '')
    )