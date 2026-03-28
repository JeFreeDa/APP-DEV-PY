import json

data = {
    "name": "홍길동",
    "age": 30,
    "city": "서울"
}

# JSON 저장
file = open("user.json", "w", encoding="utf-8")
json.dump(data, file, ensure_ascii=False, indent=4)
file.close()

print("JSON 저장 완료")

# JSON 불러오기
file = open("user.json", "r", encoding="utf-8")
loaded_data = json.load(file)
file.close()

print("불러온 데이터")
print(loaded_data)