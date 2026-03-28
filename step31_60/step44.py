items = ["사과", "바나나", "포도", "딸기", "수박"]

keyword = input("검색어 입력: ")

print("검색 결과:")

for item in items:
    if keyword in item:
        print(item)