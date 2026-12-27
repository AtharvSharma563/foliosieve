def find_index(numbers, target):
    for position in range(len(numbers)):
        if numbers[position] == target:
            return position
    return -1
            

target_index = find_index([8,3,5,3], 3)
print(target_index)

