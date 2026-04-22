from .models import Appointment


def create_appointment(patient, doctor, data):
    return Appointment.objects.create(
        patient=patient,
        doctor=doctor,
        appointment_date=data['appointment_date'],
        appointment_time=data['appointment_time'],
        reason=data['reason']
    )