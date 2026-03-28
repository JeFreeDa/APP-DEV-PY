# step34.py

print("숫자 나누기 프로그램")

try:
    num1 = int(input("첫 번째 숫자 입력: "))
    num2 = int(input("두 번째 숫자 입력: "))

    result = num1 / num2
    print("결과:", result)

except:
    print("오류 발생! 숫자를 올바르게 입력하세요.")