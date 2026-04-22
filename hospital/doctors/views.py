from rest_framework import viewsets, permissions
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Doctor
from .serializers import DoctorSerializer
from .services import update_doctor_profile


# 🔥 FULL CRUD API (CREATE + READ + UPDATE + DELETE)
class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    # OPTIONAL ROLE BASED CONTROL
    def get_queryset(self):
        user = self.request.user

        if hasattr(user, "role") and user.role in ["admin", "receptionist"]:
            return Doctor.objects.all()

        return Doctor.objects.filter(user=user)


# 🔹 DOCTOR PROFILE (HTML)
@login_required
def doctor_profile(request):
    try:
        doctor = Doctor.objects.get(user=request.user)
    except Doctor.DoesNotExist:
        messages.error(request, "Doctor profile not found")
        return redirect('dashboard')

    if request.method == "POST":
        update_doctor_profile(request.user, request.POST)
        messages.success(request, "Profile updated successfully")
        return redirect('doctor_profile')

    return render(request, 'doctor_detail.html', {'doctor': doctor})


# 🔹 DOCTOR LIST (HTML)
@login_required
def doctor_list(request):
    user = request.user

    if hasattr(user, "role") and user.role in ["admin", "receptionist"]:
        doctors = Doctor.objects.all()
    else:
        doctors = Doctor.objects.filter(user=user)

    return render(request, 'doctor_list.html', {'doctors': doctors})


# 🔹 DOCTOR DASHBOARD
@login_required
def doctor_dashboard(request):
    return render(request, 'doctor_dashboard.html')