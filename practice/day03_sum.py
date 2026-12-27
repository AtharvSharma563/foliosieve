'''
def sum_ok_totals(totals):
    totals_sum = 0
    for total in totals:
        if total <= 50:
            totals_sum += total
            print("OK")
        else:
            print("NEEDS REVIEW")
    return totals_sum

total_sum = sum_ok_totals([40, 60, 10, 25])
print(total_sum)   
'''
def sum_ok_totals(totals):
    totals_sum = 0
    for total in totals:
        if total <= 50:
            totals_sum += total
    return totals_sum

total_sum = sum_ok_totals([40, 60, 10, 25])
print(total_sum)  
