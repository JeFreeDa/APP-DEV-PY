memo = input("메모 입력: ")

file = open("memo.txt", "a", encoding="utf-8")
file.write(memo + "\n")
file.close()

print("메모 저장 완료")

file = open("memo.txt", "r", encoding="utf-8")
content = file.read()
file.close()

print("현재 메모 목록")
print(content)