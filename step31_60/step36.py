import random

lotto_numbers = random.sample(range(1, 46), 6)
sorted_numbers = sorted(lotto_numbers)

print("이번 주 로또 번호")
print(sorted_numbers)