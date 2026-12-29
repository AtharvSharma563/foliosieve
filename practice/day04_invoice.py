def check_invoice(invoice):
    if (invoice["subtotal"]+invoice["tax"])==invoice["total"]:
        return "OK"
    else:
        return "REVIEW"

invoice_a = {"invoice_number":"INV-101", "subtotal":800, "tax":144, "total":944}
invoice_b = {"invoice_number":"INV-102", "subtotal":300, "tax":54, "total":350}

print(invoice_a["invoice_number"],check_invoice(invoice_a))
print(invoice_b["invoice_number"],check_invoice(invoice_b))
invoice_b["total"] = 354
print(invoice_b["invoice_number"],check_invoice(invoice_b))
