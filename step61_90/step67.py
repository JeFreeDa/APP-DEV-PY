from flask import Flask, request, render_template_string, redirect, url_for
import mysql.connector

app = Flask(__name__)


PAGE_HTML = """
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>67단계 방명록</title>
</head>
<body>
    <h1>방명록</h1>

    <h2>글 작성</h2>
    <form method="post" action="/create">
        <div>
            <label>작성자:</label>
            <input type="text" name="writer_name" required>
        </div>
        <br>

        <div>
            <label>내용:</label><br>
            <textarea name="guest_message" rows="5" cols="40" required></textarea>
        </div>
        <br>

        <button type="submit">등록하기</button>
    </form>

    <hr>

    <h2>방명록 목록</h2>

    {% if guestbook_list %}
        <table border="1">
            <tr>
                <th>ID</th>
                <th>작성자</th>
                <th>내용</th>
                <th>작성일</th>
            </tr>

            {% for guestbook in guestbook_list %}
            <tr>
                <td>{{ guestbook[0] }}</td>
                <td>{{ guestbook[1] }}</td>
                <td>{{ guestbook[2] }}</td>
                <td>{{ guestbook[3] }}</td>
            </tr>
            {% endfor %}
        </table>
    {% else %}
        <p>아직 등록된 방명록이 없습니다.</p>
    {% endif %}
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


def create_guestbook_table():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        create_sql = """
        CREATE TABLE IF NOT EXISTS guestbook (
            id INT AUTO_INCREMENT PRIMARY KEY,
            writer VARCHAR(50) NOT NULL,
            message TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_sql)
        connection.commit()

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/")
def home():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        select_sql = """
        SELECT id, writer, message, created_at
        FROM guestbook
        ORDER BY id DESC
        """
        cursor.execute(select_sql)
        guestbook_list = cursor.fetchall()

        return render_template_string(PAGE_HTML, guestbook_list=guestbook_list)

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


@app.route("/create", methods=["POST"])
def create_guestbook():
    input_writer = request.form["writer_name"]
    input_message = request.form["guest_message"]

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        insert_sql = """
        INSERT INTO guestbook (writer, message)
        VALUES (%s, %s)
        """
        cursor.execute(insert_sql, (input_writer, input_message))
        connection.commit()

        return redirect(url_for("home"))

    except mysql.connector.Error as e:
        return f"<h1>오류 발생</h1><p>{e}</p>"

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    create_guestbook_table()
    app.run(debug=True, port=8080)