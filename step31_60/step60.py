from flask import Flask
import pymysql

app = Flask(__name__)


def get_db_connection():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="mysql",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection


@app.route("/")
def home():
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 'MySQL 연결 성공' AS message")
            result = cursor.fetchone()

        return result["message"]

    except Exception as error:
        return f"MySQL 오류 발생: {error}"

    finally:
        connection.close()


if __name__ == "__main__":
    app.run(port=5000, debug=True)