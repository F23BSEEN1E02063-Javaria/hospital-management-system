from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect

from rest_framework import generics
from rest_framework_simplejwt.views import TokenObtainPairView
from django.db.models import Sum

from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from billing.models import Invoice

from .models import User
from .serializers import UserSerializer


# 🔹 DRF REGISTER (MAIN API)
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# 🔹 JWT LOGIN
class LoginView(TokenObtainPairView):
    pass


# 🔹 HTML REGISTER (SAFE VERSION)
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=request.POST.get('email'),
            password=request.POST.get('password'),
            role=request.POST.get('role')
        )

        # ❗ SAFE: prevent duplicate profile creation
        if user.role == 'patient':
            Patient.objects.get_or_create(user=user)
        elif user.role == 'doctor':
            Doctor.objects.get_or_create(user=user)

        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'register.html')


# 🔹 HTML LOGIN
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'login.html')


# 🔹 DASHBOARD
@login_required
def dashboard(request):
    context = {
        "patients": Patient.objects.count(),
        "doctors": Doctor.objects.count(),
        "appointments": Appointment.objects.count(),
        "income": Invoice.objects.aggregate(
            Sum('total_amount')
        )['total_amount__sum'] or 0
    }

    return render(request, "dashboard.html", context)


# 🔹 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')