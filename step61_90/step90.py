import smtplib
from email.mime.text import MIMEText

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "paxige138aa@gmail.com"
SENDER_PASSWORD = "cpzrkmlebwjuryes"

RECEIVER_EMAIL = "paxige138aa@naver.com"

subject_text = "Python 200단계 90단계 테스트 메일"
body_text = """
안녕하세요.
이 메일은 Python 200단계 90단계 테스트 메일입니다.

메일 발송 시스템이 정상 동작하면
이 내용이 받은 편지함에 도착합니다.
"""

message = MIMEText(body_text, _charset="utf-8")
message["Subject"] = subject_text
message["From"] = SENDER_EMAIL
message["To"] = RECEIVER_EMAIL

try:
    smtp_connection = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    smtp_connection.starttls()
    smtp_connection.login(SENDER_EMAIL, SENDER_PASSWORD)
    smtp_connection.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, message.as_string())
    smtp_connection.quit()

    print("메일 발송 성공")
except Exception as error:
    print("메일 발송 실패")
    print(error)