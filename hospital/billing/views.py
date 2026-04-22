from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum

from .models import Invoice
from .services import calculate_total
from .utils import generate_invoice_pdf, send_invoice_email, send_sms

from appointments.models import Appointment


# 🔹 CREATE INVOICE (FIXED + SAFE)
@login_required
def create_invoice(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)

    # ❌ Prevent duplicate invoice for same appointment
    if Invoice.objects.filter(appointment=appointment).exists():
        messages.error(request, "Invoice already exists for this appointment")
        return redirect('invoice_list')

    if request.method == "POST":

        invoice = Invoice.objects.create(
            patient=appointment.patient,
            appointment=appointment,
            consultation_fee=request.POST.get('consultation_fee') or 0,
            medicine_fee=request.POST.get('medicine_fee') or 0,
            lab_fee=request.POST.get('lab_fee') or 0,
        )

        # 🔢 Calculate total
        calculate_total(invoice)

        # 📄 Generate PDF
        pdf_path = generate_invoice_pdf(invoice)

        # 📧 Send Email
        send_invoice_email(invoice)

        # 📱 Send SMS (safe check)
        if hasattr(invoice.patient, "phone") and invoice.patient.phone:
            send_sms(
                invoice.patient.phone,
                "Your invoice has been generated successfully."
            )

        messages.success(request, f"Invoice created successfully! PDF: {pdf_path}")
        return redirect('invoice_list')

    return render(request, 'create_invoice.html', {'appointment': appointment})


# 🔹 LIST INVOICES
@login_required
def invoice_list(request):
    user = request.user

    if hasattr(user, "role") and user.role == "patient":
        invoices = Invoice.objects.filter(patient__user=user)
    else:
        invoices = Invoice.objects.all()

    return render(request, 'invoice_list.html', {'invoices': invoices})


# 🔹 INVOICE DETAIL
@login_required
def invoice_detail(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)
    return render(request, 'invoice_detail.html', {'invoice': invoice})


# 🔹 DELETE INVOICE (NEW ADDITION)
@login_required
def delete_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)

    if request.method == "POST":
        invoice.delete()
        messages.success(request, "Invoice deleted successfully")
        return redirect('invoice_list')

    return render(request, 'confirm_delete.html', {'object': invoice})


# 🔹 DASHBOARD
@login_required
def billing_dashboard(request):
    total_income = Invoice.objects.aggregate(
        Sum('total_amount')
    )['total_amount__sum'] or 0

    paid = Invoice.objects.filter(is_paid=True).count()
    unpaid = Invoice.objects.filter(is_paid=False).count()

    return render(request, 'dashboard.html', {
        'total_income': total_income,
        'paid': paid,
        'unpaid': unpaid
    })