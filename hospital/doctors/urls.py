from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DoctorViewSet,
    doctor_profile,
    doctor_list,
    doctor_dashboard
)

# 🔥 Router (AUTO CRUD)
router = DefaultRouter()
router.register(r'', DoctorViewSet, basename='doctors')

urlpatterns = [
    # 🔥 API CRUD
    path('', include(router.urls)),

    # 🔹 HTML
    path('profile/', doctor_profile, name='doctor_profile'),
    path('list/', doctor_list, name='doctor_list'),
    path('dashboard/', doctor_dashboard, name='doctor_dashboard'),
]