# step35.py

print("숫자 입력 검사 프로그램")

try:
    number = int(input("숫자를 입력하세요: "))
    print("입력한 숫자:", number)

except ValueError:
    print("숫자가 아닙니다. 숫자만 입력하세요.")