# step31.py

# 1. 초기 리스트 만들기
fruits = ["사과", "바나나", "포도"]

print("초기 리스트:", fruits)

# 2. 데이터 추가
fruits.append("딸기")
print("추가 후:", fruits)

# 3. 데이터 수정
fruits[1] = "망고"
print("수정 후:", fruits)

# 4. 데이터 삭제 - 값으로 삭제
fruits.remove("포도")
print("remove 후:", fruits)

# 5. 데이터 삭제 - 위치로 삭제
removed_item = fruits.pop(0)
print("pop으로 삭제한 값:", removed_item)
print("pop 후:", fruits)

# 6. 새 데이터 다시 추가
fruits.append("수박")
fruits.append("복숭아")
print("다시 추가 후:", fruits)

# 7. del로 삭제
del fruits[1]
print("del 후:", fruits)