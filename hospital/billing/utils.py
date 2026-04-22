import os
from django.conf import settings
from django.core.mail import send_mail

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


# =========================
# 🧾 INVOICE PDF GENERATION
# =========================
def generate_invoice_pdf(invoice):

    # 📁 file path safe creation
    folder_path = os.path.join(settings.MEDIA_ROOT, 'invoices')
    os.makedirs(folder_path, exist_ok=True)

    file_name = f"invoice_{invoice.id}.pdf"
    file_path = os.path.join(folder_path, file_name)

    # 📄 PDF document
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    elements = []

    # 🧾 Header
    elements.append(Paragraph(f"<b>INVOICE ID:</b> {invoice.id}", styles['Title']))
    elements.append(Spacer(1, 10))

    # 👤 Patient & Doctor info
    elements.append(Paragraph(f"Patient: {invoice.patient.user.username}", styles['Normal']))
    elements.append(Paragraph(f"Doctor: {invoice.appointment.doctor.user.username}", styles['Normal']))
    elements.append(Spacer(1, 10))

    # 💰 Fees
    elements.append(Paragraph(f"Consultation Fee: {invoice.consultation_fee}", styles['Normal']))
    elements.append(Paragraph(f"Medicine Fee: {invoice.medicine_fee}", styles['Normal']))
    elements.append(Paragraph(f"Lab Fee: {invoice.lab_fee}", styles['Normal']))
    elements.append(Spacer(1, 10))

    # 🔥 Total
    elements.append(Paragraph(f"<b>Total Amount: {invoice.total_amount}</b>", styles['Normal']))

    # 📄 build PDF
    doc.build(elements)

    return f"invoices/{file_name}"


# =========================
# 📧 EMAIL FUNCTION
# =========================
def send_invoice_email(invoice):

    subject = "Hospital Invoice Generated"

    message = f"""
Hello {invoice.patient.user.username},

Your invoice has been generated successfully.

Total Amount: {invoice.total_amount}
Status: {'Paid' if invoice.is_paid else 'Unpaid'}

Thank you for visiting our hospital.
"""

    try:
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [invoice.patient.user.email],
            fail_silently=True   # ✅ SAFE FIX
        )
    except Exception as e:
        print("Email Error:", e)


# =========================
# 📱 SMS (DEMO ONLY)
# =========================
def send_sms(phone, message):
    print(f"[SMS SENT] To: {phone} | Message: {message}")