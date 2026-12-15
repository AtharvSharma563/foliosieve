totals = [118, 236, 1500, 500, 2200]
amount_ok_sum = 0
review_count = 0

for amount in totals:
    if amount < 1000:
        print(amount,"OK")
        amount_ok_sum += amount
    else:
        print(amount,"Needs review")
        review_count += 1

print("No. of invoices need review:", review_count)
print("Sum of total OK:",amount_ok_sum)