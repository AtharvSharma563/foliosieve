def contains_duplicate(numbers):
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        else:
            seen.add(number)
    return False

assert contains_duplicate([1, 2, 1]) == True
assert contains_duplicate([1, 2, 3]) == False
assert contains_duplicate([]) == False
print("All checks passed")

               