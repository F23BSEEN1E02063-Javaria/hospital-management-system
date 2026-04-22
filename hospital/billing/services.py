def calculate_total(invoice):
    invoice.total_amount = (
        float(invoice.consultation_fee) +
        float(invoice.medicine_fee) +
        float(invoice.lab_fee)
    )
    invoice.save()
    return invoice