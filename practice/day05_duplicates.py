def count_repeats(invoice_numbers):
    seen = set()
    counter = 0
    for invoice in invoice_numbers:
        if invoice in seen:
            counter += 1
        else:
            seen.add(invoice)
    return counter

def calculate_total(subtotal, tax):
    return subtotal + tax

print(count_repeats(["INV-202", "INV-202", "INV-203", "INV-201", "INV-202"]))

assert count_repeats(["INV-202", "INV-202", "INV-203", "INV-201", "INV-202"]) == 2
assert calculate_total(200,50) == 250
assert calculate_total(200,31) == 231
assert count_repeats([]) == 0
print("All checks passed")
