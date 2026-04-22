from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from rest_framework import generics, permissions

from .models import Appointment
from .serializers import AppointmentSerializer
from .services import create_appointment

from patients.models import Patient
from doctors.models import Doctor


# 🔹 API LIST
class AppointmentListAPI(generics.ListAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]


# 🔹 API CREATE
class AppointmentCreateAPI(generics.CreateAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]


# 🔹 API DETAIL (ADDED)
class AppointmentDetailAPI(generics.RetrieveAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]


# 🔹 API DELETE (ADDED)
class AppointmentDeleteAPI(generics.DestroyAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]


# 🔹 BOOK APPOINTMENT (HTML)
@login_required
def book_appointment(request):
    doctors = Doctor.objects.all()

    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, "Patient profile not found")
        return redirect('dashboard')

    if request.method == "POST":
        doctor_id = request.POST.get('doctor')

        doctor = get_object_or_404(Doctor, id=doctor_id)

        create_appointment(patient, doctor, request.POST)

        messages.success(request, "Appointment booked successfully")
        return redirect('appointment_list')

    return render(request, 'book_appointment.html', {'doctors': doctors})


# 🔹 APPOINTMENT LIST
@login_required
def appointment_list(request):
    user = request.user

    if hasattr(user, "role") and user.role == "doctor":
        appointments = Appointment.objects.filter(doctor__user=user)

    elif hasattr(user, "role") and user.role == "patient":
        appointments = Appointment.objects.filter(patient__user=user)

    else:
        appointments = Appointment.objects.all()

    return render(request, 'appointment_list.html', {'appointments': appointments})


# 🔹 DELETE APPOINTMENT (NEW)
@login_required
def delete_appointment(request, pk):
    appointment = get_object_or_404(Appointment, id=pk)

    if request.method == "POST":
        appointment.delete()
        messages.success(request, "Appointment deleted successfully")
        return redirect('appointment_list')

    return render(request, 'confirm_delete.html', {'object': appointment})