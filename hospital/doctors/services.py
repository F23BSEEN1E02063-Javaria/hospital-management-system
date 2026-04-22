from .models import Doctor


def update_doctor_profile(user, data):
    doctor = Doctor.objects.get(user=user)

    doctor.specialization = data.get('specialization', doctor.specialization)
    doctor.phone = data.get('phone', doctor.phone)
    doctor.experience_years = data.get('experience_years', doctor.experience_years)
    doctor.available_from = data.get('available_from', doctor.available_from)
    doctor.available_to = data.get('available_to', doctor.available_to)

    doctor.save()
    return doctor