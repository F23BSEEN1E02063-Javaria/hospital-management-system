from django.urls import path
from .views import (
    AppointmentListAPI,
    AppointmentCreateAPI,
    AppointmentDetailAPI,
    AppointmentDeleteAPI,
    book_appointment,
    appointment_list,
    delete_appointment
)

urlpatterns = [
    # 🔹 API ROUTES
    path('api/', AppointmentListAPI.as_view(), name='appointment_list_api'),
    path('api/create/', AppointmentCreateAPI.as_view(), name='appointment_create_api'),
    path('api/<int:pk>/', AppointmentDetailAPI.as_view(), name='appointment_detail_api'),
    path('api/delete/<int:pk>/', AppointmentDeleteAPI.as_view(), name='appointment_delete_api'),

    # 🔹 HTML ROUTES
    path('book/', book_appointment, name='book_appointment'),
    path('list/', appointment_list, name='appointment_list'),
    path('delete/<int:pk>/', delete_appointment, name='appointment_delete'),
]