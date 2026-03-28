import bcrypt

# 사용자가 입력한 비밀번호
plain_password = "1234"

# bytes 변환
password_bytes = plain_password.encode("utf-8")

# salt 생성 + 암호화
hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

print("원본 비밀번호:", plain_password)
print("암호화 비밀번호:", hashed_password.decode("utf-8"))

# 로그인 검증 예제
login_input = "1234".encode("utf-8")

is_match = bcrypt.checkpw(login_input, hashed_password)

print("비밀번호 일치 여부:", is_match)