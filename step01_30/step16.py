age = int(input("나이를 입력하세요: "))

if age < 13:
    print("어린이 사용자")
elif age < 20:
    print("청소년 사용자")
elif age < 65:
    print("성인 사용자")
else:
    print("시니어 사용자")