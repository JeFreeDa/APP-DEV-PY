# step33.py

# 가계부 리스트
expenses = []

# 1. 항목 추가
expenses.append("점심 8000원")
expenses.append("커피 4500원")
expenses.append("교통비 1350원")

print("현재 가계부 목록")
for item in expenses:
    print(item)

print("----------------")

# 2. 항목 삭제
expenses.remove("커피 4500원")

print("삭제 후 가계부 목록")
for item in expenses:
    print(item)

print("----------------")

# 3. 새 항목 추가
expenses.append("저녁 12000원")

print("최종 가계부 목록")
for item in expenses:
    print(item)