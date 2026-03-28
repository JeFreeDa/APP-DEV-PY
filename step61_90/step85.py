from flask import Flask, request, jsonify, render_template_string
import pymysql

app = Flask(__name__)


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="python200_db",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


@app.route("/")
def home():
    html = """
    <!doctype html>
    <html lang="ko">
    <head>
        <meta charset="utf-8">
        <title>85단계 - 아이디 중복 체크</title>
    </head>
    <body>
        <h1>회원가입 - 아이디 중복 체크</h1>

        <p>
            <input type="text" id="username" placeholder="아이디 입력">
            <button type="button" onclick="checkUsername()">중복 확인</button>
        </p>

        <div id="resultBox">여기에 결과가 표시됩니다.</div>

        <script>
            async function checkUsername() {
                const usernameInput = document.getElementById("username");
                const resultBox = document.getElementById("resultBox");
                const usernameValue = usernameInput.value.trim();

                if (usernameValue === "") {
                    resultBox.innerText = "아이디를 입력하세요.";
                    return;
                }

                const response = await fetch("/api/check-username", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        username: usernameValue
                    })
                });

                const result = await response.json();

                if (result.available) {
                    resultBox.innerText = "사용 가능한 아이디입니다.";
                } else {
                    resultBox.innerText = "이미 사용 중인 아이디입니다.";
                }
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html)


@app.route("/api/check-username", methods=["POST"])
def check_username():
    request_data = request.get_json()

    if not request_data:
        return jsonify({
            "available": False,
            "message": "JSON 데이터가 없습니다."
        }), 400

    username = request_data.get("username", "").strip()

    if username == "":
        return jsonify({
            "available": False,
            "message": "아이디가 비어 있습니다."
        }), 400

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        select count(*) as cnt
        from users
        where username = %s
    """
    cursor.execute(sql, (username,))
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    exists = row["cnt"] > 0

    return jsonify({
        "available": not exists,
        "message": "조회 완료"
    })


if __name__ == "__main__":
    app.run(debug=True)