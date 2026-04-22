from .models import Patient

def update_patient_profile(user, data):
    patient = Patient.objects.get(user=user)

    patient.age = data.get('age', patient.age)
    patient.phone = data.get('phone', patient.phone)
    patient.address = data.get('address', patient.address)
    patient.medical_history = data.get('medical_history', patient.medical_history)

    patient.save()
    return patient