from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from rest_framework import generics, permissions

from .models import Prescription
from .serializers import PrescriptionSerializer
from .services import create_prescription

from appointments.models import Appointment


# 🔹 API LIST
class PrescriptionListAPI(generics.ListAPIView):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.IsAuthenticated]


# 🔹 ADD PRESCRIPTION (HTML - Doctor only)
@login_required
def add_prescription(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # 🔥 FIX: duplicate check
    if Prescription.objects.filter(appointment=appointment).exists():
        messages.error(request, "Prescription already exists for this appointment")
        return redirect('prescription_list')

    if request.method == "POST":
        create_prescription(appointment, request.POST)
        messages.success(request, "Prescription added successfully")
        return redirect('prescription_list')

    return render(request, 'add_prescription.html', {'appointment': appointment})


# 🔹 LIST PRESCRIPTIONS
@login_required
def prescription_list(request):
    user = request.user

    if user.role == "doctor":
        prescriptions = Prescription.objects.filter(doctor__user=user)
    elif user.role == "patient":
        prescriptions = Prescription.objects.filter(patient__user=user)
    else:
        prescriptions = Prescription.objects.all()

    return render(request, 'prescription_list.html', {'prescriptions': prescriptions})