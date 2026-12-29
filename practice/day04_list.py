'''
def check_invoice(invoice):
    final_total = 0
    for invoice in invoices:
        print(invoice["invoice_number"])
        if (invoice["subtotal"]+invoice["tax"])==invoice["total"]:
            print("OK")
        else:
            print("REVIEW")
            final_total += invoice["total"]
    return final_total


invoices = [
    {"invoice_number": "INV-201", "subtotal": 100, "tax": 18, "total": 118},
    {"invoice_number": "INV-202", "subtotal": 200, "tax": 36, "total": 240},
    {"invoice_number": "INV-203", "subtotal": 500, "tax": 90, "total": 600},
]

print(check_invoice(invoices))
'''
def check_invoice(invoice):
    if (invoice["subtotal"]+invoice["tax"])==invoice["total"]:
        return "OK"
    else:
        return "REVIEW"

invoices = [
    {"invoice_number": "INV-201", "subtotal": 100, "tax": 18, "total": 118},
    {"invoice_number": "INV-202", "subtotal": 200, "tax": 36, "total": 240},
    {"invoice_number": "INV-203", "subtotal": 500, "tax": 90, "total": 600},
]

review_total = 0
for invoice in invoices:
    status = (check_invoice(invoice))
    print(invoice["invoice_number"],status)
    if status == "REVIEW":
        review_total += invoice["total"]
print(review_total)
    