from flask import Flask, request, render_template_string, redirect, url_for
import mysql.connector

app = Flask(__name__)


LIST_HTML = """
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
            <th>수정</th>
            <th>삭제</th>
        </tr>

        {% for member in members %}
        <tr>
            <td>{{ member[0] }}</td>
            <td>{{ member[1] }}</td>
            <td>{{ member[2] }}</td>
            <td>{{ member[3] }}</td>
            <td>{{ member[4] }}</td>
            <td>
                <a href="/edit/{{ member[0] }}">수정하기</a>
            </td>
            <td>
                <form method="post" action="/delete/{{ member[0] }}" style="display:inline;">
                    <button type="submit">삭제하기</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""


EDIT_HTML = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>회원 수정</title>
</head>
<body>
    <h1>회원 정보 수정</h1>

    <form method="post" action="/update/{{ member[0] }}">
        <div>
            <label>이름:</label>
            <input type="text" name="user_name" value="{{ member[1] }}" required>
        </div>
        <br>

        <div>
            <label>나이:</label>
            <input type="number" name="user_age" value="{{ member[2] }}" required>
        </div>
        <br>

        <div>
            <label>이메일:</label>
            <input type="email" name="user_email" value="{{ member[3] }}" required>
        </div>
        <br>

        <button type="submit">수정 완료</button>
    </form>

    <br>
    <a href="/">목록으로 돌아가기</a>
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

        return render_template_string(LIST_HTML, members=members)

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/edit/<int:member_id>")
def edit_member(member_id):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        select_one_sql = "SELECT * FROM members WHERE id = %s"
        cursor.execute(select_one_sql, (member_id,))
        member = cursor.fetchone()

        if member is None:
            return "<h1>해당 회원이 없습니다.</h1>"

        return render_template_string(EDIT_HTML, member=member)

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/update/<int:member_id>", methods=["POST"])
def update_member(member_id):
    input_name = request.form["user_name"]
    input_age = request.form["user_age"]
    input_email = request.form["user_email"]

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        update_sql = """
        UPDATE members
        SET name = %s, age = %s, email = %s
        WHERE id = %s
        """
        cursor.execute(update_sql, (input_name, input_age, input_email, member_id))
        connection.commit()

        return redirect(url_for("member_list"))

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/delete/<int:member_id>", methods=["POST"])
def delete_member(member_id):
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        delete_sql = "DELETE FROM members WHERE id = %s"
        cursor.execute(delete_sql, (member_id,))
        connection.commit()

        return redirect(url_for("member_list"))

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(debug=True, port=8080)