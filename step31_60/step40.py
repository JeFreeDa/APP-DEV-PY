file = open("config.txt", "w", encoding="utf-8")

file.write("username=admin\n")
file.write("theme=dark\n")
file.write("language=ko\n")

file.close()

print("설정 파일 저장 완료")