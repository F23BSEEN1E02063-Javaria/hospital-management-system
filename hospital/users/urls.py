from django.urls import path
from .views import (
    RegisterView, LoginView,
    register_view, login_view,
    dashboard, logout_view
)

urlpatterns = [
    # 🔹 API (DRF)
    path('api/register/', RegisterView.as_view(), name='api_register'),
    path('api/login/', LoginView.as_view(), name='api_login'),

    # 🔹 HTML Views
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),
]