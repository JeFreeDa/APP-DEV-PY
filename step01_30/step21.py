# step21.py

def add_numbers(first_number, second_number):
    return first_number + second_number


def subtract_numbers(first_number, second_number):
    return first_number - second_number


def multiply_numbers(first_number, second_number):
    return first_number * second_number


def divide_numbers(first_number, second_number):
    if second_number == 0:
        return "0으로 나눌 수 없습니다."
    return first_number / second_number


number1 = int(input("첫 번째 숫자를 입력하세요: "))
number2 = int(input("두 번째 숫자를 입력하세요: "))

print("더하기 결과:", add_numbers(number1, number2))
print("빼기 결과:", subtract_numbers(number1, number2))
print("곱하기 결과:", multiply_numbers(number1, number2))
print("나누기 결과:", divide_numbers(number1, number2))