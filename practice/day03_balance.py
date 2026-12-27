def calculate_balance(total, paid):
    return total - paid

def get_status(balance):
    if balance == 0:
        return "PAID"
    else:
        return "PENDING"

balance_a = calculate_balance(500, 500)
balance_b = calculate_balance(250, 100)
balance_c = calculate_balance(800, 799)

print(balance_a)
print(get_status(balance_a))
print(balance_b)
print(get_status(balance_b))
print(balance_c)
print(get_status(balance_c))

