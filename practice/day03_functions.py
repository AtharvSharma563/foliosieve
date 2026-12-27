invoice_total = 240

def calculate_total(subtotal, tax):
    return subtotal + tax

second_amount = calculate_total(200,36)
if second_amount == invoice_total:
    print("OK")
else: 
    print("REVIEW")