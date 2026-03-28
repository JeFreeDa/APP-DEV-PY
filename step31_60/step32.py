# step32.py

# 1. 리스트 데이터
numbers = [10, 20, 30, 40, 50]

# 2. 숫자 → 문자열 변환
str_numbers = list(map(str, numbers))

# 3. join으로 문자열 결합
result = ", ".join(str_numbers)

print("리스트:", numbers)
print("문자열:", result)

# 4. 이름 리스트
names = ["김철수", "이영희", "박민수"]

# 5. 바로 join 사용
name_result = " | ".join(names)

print("이름 목록:", name_result)

# 6. 화면용 문장 만들기
message = "참여자: " + ", ".join(names)
print(message)