file = open("memo.txt", "r", encoding="utf-8")

content = file.read()

print("파일 내용:")
print(content)

file.close()