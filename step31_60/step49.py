from datetime import datetime

def save_error_log(error_message):
    log_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file = open("error_log.txt", "a", encoding="utf-8")
    file.write(f"[{log_time}] {error_message}\n")
    file.close()

def main():
    print("=== 버그 리포트 생성기 ===")

    try:
        number = int(input("숫자를 입력하세요: "))
        result = 100 / number
        print(f"계산 결과: {result}")

    except Exception as error:
        error_text = f"오류 발생: {error}"
        print(error_text)
        save_error_log(error_text)
        print("오류 내용이 error_log.txt 파일에 저장되었습니다.")

main()