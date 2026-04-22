from django.urls import path
from .views import (
    PrescriptionListAPI,
    add_prescription,
    prescription_list
)

urlpatterns = [
    # API
    path('api/', PrescriptionListAPI.as_view()),

    # Frontend
    path('add/<int:appointment_id>/', add_prescription, name='add_prescription'),
    path('list/', prescription_list, name='prescription_list'),
]