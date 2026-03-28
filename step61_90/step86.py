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
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )


@app.route("/")
def home():
    html = """
    <!doctype html>
    <html lang="ko">
    <head>
        <meta charset="utf-8">
        <title>86단계 - 댓글 시스템 기초</title>
    </head>
    <body>
        <h1>댓글 시스템 기초</h1>

        <div style="margin-bottom: 20px;">
            <input type="text" id="writer" placeholder="작성자" style="width: 200px;">
            <input type="text" id="content" placeholder="댓글 내용" style="width: 400px;">
            <button type="button" onclick="addComment()">댓글 등록</button>
        </div>

        <div id="messageBox" style="margin-bottom: 20px; color: blue;"></div>

        <h3>댓글 목록</h3>
        <div id="commentList"></div>

        <script>
            async function loadComments() {
                const response = await fetch("/api/comments");
                const result = await response.json();

                const commentListArea = document.getElementById("commentList");

                if (!result.success) {
                    commentListArea.innerHTML = "<p>댓글을 불러오지 못했습니다.</p>";
                    return;
                }

                if (result.comments.length === 0) {
                    commentListArea.innerHTML = "<p>아직 댓글이 없습니다.</p>";
                    return;
                }

                let htmlText = "";

                for (const commentItem of result.comments) {
                    htmlText += `
                        <div style="margin-bottom:12px; padding:10px; border:1px solid #ccc;">
                            <p><b>번호:</b> ${commentItem.id}</p>
                            <p><b>작성자:</b> ${commentItem.writer}</p>
                            <p><b>내용:</b> ${commentItem.content}</p>
                            <p><b>작성일:</b> ${commentItem.created_at}</p>
                        </div>
                    `;
                }

                commentListArea.innerHTML = htmlText;
            }

            async function addComment() {
                const writerInput = document.getElementById("writer");
                const contentInput = document.getElementById("content");
                const messageBox = document.getElementById("messageBox");

                const writerValue = writerInput.value.trim();
                const contentValue = contentInput.value.trim();

                if (writerValue === "" || contentValue === "") {
                    messageBox.innerText = "작성자와 댓글 내용을 모두 입력하세요.";
                    return;
                }

                const response = await fetch("/api/comments", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        writer: writerValue,
                        content: contentValue
                    })
                });

                const result = await response.json();

                if (result.success) {
                    messageBox.innerText = result.message;
                    writerInput.value = "";
                    contentInput.value = "";
                    await loadComments();
                } else {
                    messageBox.innerText = "실패: " + result.message;
                }
            }

            loadComments();
        </script>
    </body>
    </html>
    """
    return render_template_string(html)


@app.route("/api/comments", methods=["GET"])
def get_comments():
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        select id, writer, content, created_at
        from comments
        order by id desc
    """
    cursor.execute(sql)
    comment_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "comments": comment_list
    })


@app.route("/api/comments", methods=["POST"])
def add_comment():
    request_data = request.get_json()

    if not request_data:
        return jsonify({
            "success": False,
            "message": "JSON 데이터가 없습니다."
        }), 400

    writer = request_data.get("writer", "").strip()
    content = request_data.get("content", "").strip()

    if writer == "" or content == "":
        return jsonify({
            "success": False,
            "message": "작성자와 댓글 내용을 모두 입력하세요."
        }), 400

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        insert into comments (writer, content)
        values (%s, %s)
    """
    cursor.execute(sql, (writer, content))

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "message": "댓글이 등록되었습니다."
    })


if __name__ == "__main__":
    app.run(debug=True)