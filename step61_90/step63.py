from flask import Flask, request, render_template_string
import mysql.connector

app = Flask(__name__)


HTML_FORM = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>63단계 회원 등록</title>
</head>
<body>
    <h1>회원 등록</h1>

    <form method="post" action="/register">
        <div>
            <label>이름:</label>
            <input type="text" name="user_name" required>
        </div>
        <br>

        <div>
            <label>나이:</label>
            <input type="number" name="user_age" required>
        </div>
        <br>

        <div>
            <label>이메일:</label>
            <input type="email" name="user_email" required>
        </div>
        <br>

        <button type="submit">회원 등록</button>
    </form>
</body>
</html>
"""


HTML_RESULT = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>등록 결과</title>
</head>
<body>
    <h1>회원 등록 완료</h1>
    <p>이름: {{ name }}</p>
    <p>나이: {{ age }}</p>
    <p>이메일: {{ email }}</p>
    <a href="/">다시 등록하기</a>
</body>
</html>
"""


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="python200_db"
    )


@app.route("/")
def home():
    return render_template_string(HTML_FORM)


@app.route("/register", methods=["POST"])
def register():
    input_name = request.form["user_name"]
    input_age = request.form["user_age"]
    input_email = request.form["user_email"]

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        insert_sql = """
        INSERT INTO members (name, age, email)
        VALUES (%s, %s, %s)
        """
        cursor.execute(insert_sql, (input_name, input_age, input_email))
        connection.commit()

        return render_template_string(
            HTML_RESULT,
            name=input_name,
            age=input_age,
            email=input_email
        )

    except mysql.connector.Error as e:
        return f"""
        <h1>오류 발생</h1>
        <p>{e}</p>
        <a href="/">다시 입력하기</a>
        """

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(debug=True, port=8080)