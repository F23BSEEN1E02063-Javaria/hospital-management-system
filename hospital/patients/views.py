from rest_framework import viewsets, permissions
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Patient
from .serializers import PatientSerializer
from .services import update_patient_profile


# 🔥 FULL CRUD API (CREATE + READ + UPDATE + DELETE)
class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    # OPTIONAL: better control (doctor/admin only)
    def get_queryset(self):
        user = self.request.user

        # doctors/admin see all
        if hasattr(user, "role") and user.role in ["doctor", "admin"]:
            return Patient.objects.all()

        # patient only sees self
        return Patient.objects.filter(user=user)


# 🔹 HTML PROFILE VIEW (single patient)
@login_required
def patient_profile(request):
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, "Patient profile not found")
        return redirect('dashboard')

    if request.method == "POST":
        update_patient_profile(request.user, request.POST)
        messages.success(request, "Profile updated successfully")
        return redirect('patient_profile')

    return render(request, 'patient_detail.html', {'patient': patient})


# 🔹 HTML LIST VIEW (admin/doctor view)
@login_required
def patient_list(request):
    user = request.user

    if hasattr(user, "role") and user.role in ["doctor", "admin"]:
        patients = Patient.objects.all()
    else:
        patients = Patient.objects.filter(user=user)

    return render(request, 'patient_list.html', {'patients': patients})