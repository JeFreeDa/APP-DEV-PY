import json
from datetime import datetime

DATA_FILE = "portfolio_data.json"
ERROR_LOG_FILE = "error_log.txt"


def save_error_log(error_message):
    log_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file = open(ERROR_LOG_FILE, "a", encoding="utf-8")
    file.write(f"[{log_time}] {error_message}\n")
    file.close()


def load_portfolio():
    try:
        file = open(DATA_FILE, "r", encoding="utf-8")
        data = json.load(file)
        file.close()
        return data
    except FileNotFoundError:
        return []
    except Exception as error:
        save_error_log(f"불러오기 오류: {error}")
        return []


def save_portfolio(portfolio_list):
    try:
        file = open(DATA_FILE, "w", encoding="utf-8")
        json.dump(portfolio_list, file, ensure_ascii=False, indent=4)
        file.close()
        print("포트폴리오가 저장되었습니다.")
    except Exception as error:
        print(f"저장 중 오류 발생: {error}")
        save_error_log(f"저장 오류: {error}")


def add_item(portfolio_list):
    try:
        name = input("자산 이름을 입력하세요: ")
        asset_type = input("자산 종류를 입력하세요(주식/코인/현금 등): ")
        amount = int(input("수량을 입력하세요: "))
        price = int(input("가격을 입력하세요: "))

        item = {
            "name": name,
            "type": asset_type,
            "amount": amount,
            "price": price
        }

        portfolio_list.append(item)
        print("자산이 추가되었습니다.")

    except ValueError:
        print("숫자는 정수로 입력해야 합니다.")
        save_error_log("입력값 오류: 수량 또는 가격에 숫자가 아닌 값 입력")
    except Exception as error:
        print(f"자산 추가 중 오류 발생: {error}")
        save_error_log(f"자산 추가 오류: {error}")


def show_items(portfolio_list):
    if len(portfolio_list) == 0:
        print("등록된 자산이 없습니다.")
        return

    print("\n=== 내 포트폴리오 목록 ===")
    for index, item in enumerate(portfolio_list, start=1):
        total_price = item["amount"] * item["price"]
        print(f"{index}. 이름: {item['name']}")
        print(f"   종류: {item['type']}")
        print(f"   수량: {item['amount']}")
        print(f"   가격: {item['price']}")
        print(f"   총액: {total_price}")


def search_items(portfolio_list):
    keyword = input("검색할 자산 이름을 입력하세요: ")

    result = []
    for item in portfolio_list:
        if keyword in item["name"]:
            result.append(item)

    if len(result) == 0:
        print("검색 결과가 없습니다.")
        return

    print("\n=== 검색 결과 ===")
    for index, item in enumerate(result, start=1):
        print(f"{index}. {item['name']} / {item['type']} / 수량 {item['amount']} / 가격 {item['price']}")


def sort_items(portfolio_list):
    if len(portfolio_list) == 0:
        print("정렬할 데이터가 없습니다.")
        return

    sorted_list = sorted(portfolio_list, key=lambda item: item["name"])

    print("\n=== 이름순 정렬 결과 ===")
    for index, item in enumerate(sorted_list, start=1):
        print(f"{index}. {item['name']} / {item['type']} / 수량 {item['amount']} / 가격 {item['price']}")


def main():
    portfolio_list = load_portfolio()

    while True:
        print("\n=== 포트폴리오 관리 콘솔 앱 ===")
        print("1. 자산 추가")
        print("2. 자산 조회")
        print("3. 자산 검색")
        print("4. 자산 정렬")
        print("5. 저장")
        print("0. 종료")

        try:
            menu = input("메뉴 번호를 입력하세요: ")

            if menu == "1":
                add_item(portfolio_list)

            elif menu == "2":
                show_items(portfolio_list)

            elif menu == "3":
                search_items(portfolio_list)

            elif menu == "4":
                sort_items(portfolio_list)

            elif menu == "5":
                save_portfolio(portfolio_list)

            elif menu == "0":
                print("프로그램을 종료합니다.")
                break

            else:
                print("올바른 메뉴 번호를 입력하세요.")

        except Exception as error:
            print(f"실행 중 오류 발생: {error}")
            save_error_log(f"메인 루프 오류: {error}")


main()