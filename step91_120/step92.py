from flask import Flask, request, jsonify, render_template_string
from sqlalchemy import create_engine, text
import bcrypt

app = Flask(__name__)
app.json.ensure_ascii = False

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)

MAX_FAILED_COUNT = 5

HTML_PAGE = """
<!doctype html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <title>92단계 - 로그인 잠금 기능</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            background: #f7f7f7;
        }
        .wrap {
            max-width: 700px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        }
        h1, h2 {
            margin-bottom: 12px;
        }
        form {
            margin-bottom: 30px;
            padding: 20px;
            border: 1px solid #ddd;
            border-radius: 10px;
        }
        input {
            width: 100%;
            padding: 10px;
            margin-bottom: 12px;
            box-sizing: border-box;
        }
        button {
            padding: 10px 16px;
            cursor: pointer;
        }
        .msg {
            margin-top: 10px;
            padding: 10px;
            background: #f0f0f0;
            border-radius: 8px;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>
    <div class="wrap">
        <h1>92단계 - 로그인 잠금 기능</h1>

        <h2>1. 테스트용 비밀번호 설정</h2>
        <form id="setPasswordForm">
            <input type="text" name="username" placeholder="아이디 (예: admin1)" />
            <input type="password" name="password" placeholder="새 비밀번호 (예: 1234)" />
            <button type="submit">비밀번호 저장</button>
            <div id="setPasswordResult" class="msg"></div>
        </form>

        <h2>2. 로그인 테스트</h2>
        <form id="loginForm">
            <input type="text" name="username" placeholder="아이디" />
            <input type="password" name="password" placeholder="비밀번호" />
            <button type="submit">로그인</button>
            <div id="loginResult" class="msg"></div>
        </form>
    </div>

    <script>
        document.getElementById("setPasswordForm").addEventListener("submit", async function (event) {
            event.preventDefault();

            const formData = new FormData(event.target);

            const response = await fetch("/set-password", {
                method: "POST",
                body: formData
            });

            const result = await response.json();
            document.getElementById("setPasswordResult").textContent =
                JSON.stringify(result, null, 2);
        });

        document.getElementById("loginForm").addEventListener("submit", async function (event) {
            event.preventDefault();

            const formData = new FormData(event.target);

            const response = await fetch("/login", {
                method: "POST",
                body: formData
            });

            const result = await response.json();
            document.getElementById("loginResult").textContent =
                JSON.stringify(result, null, 2);
        });
    </script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML_PAGE)


@app.route("/set-password", methods=["POST"])
def set_password():
    username_value = request.form.get("username", "").strip()
    password_value = request.form.get("password", "").strip()

    if not username_value or not password_value:
        return jsonify({
            "success": False,
            "message": "아이디와 새 비밀번호를 입력하세요."
        }), 400

    select_sql = text("""
        SELECT id, username
        FROM users
        WHERE username = :username
    """)

    with engine.connect() as connection:
        user_row = connection.execute(
            select_sql,
            {"username": username_value}
        ).mappings().first()

    if not user_row:
        return jsonify({
            "success": False,
            "message": "존재하지 않는 아이디입니다."
        }), 404

    hashed_password_value = bcrypt.hashpw(
        password_value.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    update_sql = text("""
        UPDATE users
        SET passwd_hash = :passwd_hash,
            failed_count = 0,
            is_locked = 0
        WHERE id = :id
    """)

    with engine.begin() as connection:
        connection.execute(update_sql, {
            "passwd_hash": hashed_password_value,
            "id": user_row["id"]
        })

    return jsonify({
        "success": True,
        "message": f"{username_value} 계정의 비밀번호 저장 완료",
        "hashed_preview": hashed_password_value[:20] + "..."
    }), 200


@app.route("/login", methods=["POST"])
def login():
    username_value = request.form.get("username", "").strip()
    password_value = request.form.get("password", "").strip()

    if not username_value or not password_value:
        return jsonify({
            "success": False,
            "message": "아이디와 비밀번호를 입력하세요."
        }), 400

    select_sql = text("""
        SELECT id, username, role, passwd_hash, failed_count, is_locked
        FROM users
        WHERE username = :username
    """)

    with engine.connect() as connection:
        user_row = connection.execute(
            select_sql,
            {"username": username_value}
        ).mappings().first()

    if not user_row:
        return jsonify({
            "success": False,
            "message": "존재하지 않는 아이디입니다."
        }), 404

    if int(user_row["is_locked"]) == 1:
        return jsonify({
            "success": False,
            "message": "잠긴 계정입니다."
        }), 403

    stored_hash_value = user_row["passwd_hash"]

    if stored_hash_value is None:
        return jsonify({
            "success": False,
            "message": "해당 계정은 비밀번호가 아직 설정되지 않았습니다."
        }), 400

    stored_hash_text = str(stored_hash_value).strip()

    if stored_hash_text == "" or stored_hash_text == "0":
        return jsonify({
            "success": False,
            "message": "해당 계정은 비밀번호가 아직 설정되지 않았습니다."
        }), 400

    try:
        password_ok = bcrypt.checkpw(
            password_value.encode("utf-8"),
            stored_hash_text.encode("utf-8")
        )
    except ValueError:
        return jsonify({
            "success": False,
            "message": "저장된 비밀번호 형식이 올바르지 않습니다."
        }), 400

    if password_ok:
        reset_sql = text("""
            UPDATE users
            SET failed_count = 0,
                is_locked = 0
            WHERE id = :id
        """)

        with engine.begin() as connection:
            connection.execute(reset_sql, {"id": user_row["id"]})

        return jsonify({
            "success": True,
            "message": "로그인 성공",
            "username": user_row["username"],
            "role": user_row["role"]
        }), 200

    new_failed_count = int(user_row["failed_count"]) + 1
    lock_value = 1 if new_failed_count >= MAX_FAILED_COUNT else 0

    update_sql = text("""
        UPDATE users
        SET failed_count = :failed_count,
            is_locked = :is_locked
        WHERE id = :id
    """)

    with engine.begin() as connection:
        connection.execute(update_sql, {
            "failed_count": new_failed_count,
            "is_locked": lock_value,
            "id": user_row["id"]
        })

    if lock_value == 1:
        return jsonify({
            "success": False,
            "message": f"비밀번호 {MAX_FAILED_COUNT}회 실패로 계정이 잠겼습니다."
        }), 403

    remain_count = MAX_FAILED_COUNT - new_failed_count

    return jsonify({
        "success": False,
        "message": f"비밀번호가 틀렸습니다. 남은 기회: {remain_count}회"
    }), 401


if __name__ == "__main__":
    app.run(debug=True)