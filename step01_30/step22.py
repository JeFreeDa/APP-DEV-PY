# step22.py

def make_greeting(name, level):
    message = f"{level} {name}님, 환영합니다."
    return message


user_name = input("이름을 입력하세요: ")
user_level = input("등급을 입력하세요: ")

result = make_greeting(user_name, user_level)

print(result)