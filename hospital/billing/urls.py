from django.urls import path
from .views import (
    create_invoice,
    invoice_list,
    invoice_detail,
    delete_invoice,
    billing_dashboard
)

urlpatterns = [
    # 🔹 CREATE INVOICE
    path('create/<int:appointment_id>/', create_invoice, name='create_invoice'),

    # 🔹 LIST ALL INVOICES
    path('list/', invoice_list, name='invoice_list'),

    # 🔹 INVOICE DETAIL
    path('detail/<int:invoice_id>/', invoice_detail, name='invoice_detail'),

    # 🔹 DELETE INVOICE
    path('delete/<int:invoice_id>/', delete_invoice, name='delete_invoice'),

    # 🔹 DASHBOARD
    path('dashboard/', billing_dashboard, name='billing_dashboard'),
]