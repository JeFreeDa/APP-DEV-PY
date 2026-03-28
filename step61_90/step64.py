from flask import Flask, render_template_string
import mysql.connector

app = Flask(__name__)


HTML_LIST = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>회원 목록</title>
</head>
<body>
    <h1>회원 목록</h1>

    <table border="1">
        <tr>
            <th>ID</th>
            <th>이름</th>
            <th>나이</th>
            <th>이메일</th>
            <th>가입일</th>
        </tr>

        {% for member in members %}
        <tr>
            <td>{{ member[0] }}</td>
            <td>{{ member[1] }}</td>
            <td>{{ member[2] }}</td>
            <td>{{ member[3] }}</td>
            <td>{{ member[4] }}</td>
        </tr>
        {% endfor %}
    </table>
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
def member_list():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        select_sql = "SELECT * FROM members ORDER BY id DESC"
        cursor.execute(select_sql)

        members = cursor.fetchall()

        return render_template_string(HTML_LIST, members=members)

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(debug=True, port=8080)