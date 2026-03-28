def my_decorator(original_function):
    def wrapper():
        print("=== 함수 실행 전에 추가 작업 ===")
        original_function()
        print("=== 함수 실행 후에 추가 작업 ===")

    return wrapper


@my_decorator
def say_hello():
    print("안녕하세요. step102 함수가 실행되었습니다.")


say_hello()