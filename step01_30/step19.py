numbers = [10, 25, 7, 32, 18]

max_value = numbers[0]

for num in numbers:
    if num > max_value:
        max_value = num

print("최대값:", max_value)