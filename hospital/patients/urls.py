from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientViewSet, patient_profile, patient_list

# 🔥 DRF Router (AUTO CRUD)
router = DefaultRouter()
router.register(r'', PatientViewSet, basename='patients')

urlpatterns = [
    # 🔥 API CRUD
    path('', include(router.urls)),

    # 🔹 HTML views
    path('profile/', patient_profile, name='patient_profile'),
    path('list/', patient_list, name='patient_list'),
]