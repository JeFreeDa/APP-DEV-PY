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
        <title>87단계 - 답글 로직</title>
    </head>
    <body>
        <h1>댓글 / 답글 시스템</h1>

        <div style="margin-bottom:20px; padding:10px; border:1px solid #ccc;">
            <h3>원댓글 작성</h3>
            <input type="text" id="writer" placeholder="작성자" style="width:200px;">
            <input type="text" id="content" placeholder="댓글 내용" style="width:400px;">
            <button type="button" onclick="addComment()">댓글 등록</button>
        </div>

        <div id="messageBox" style="margin-bottom:20px; color:blue;"></div>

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
                        <div style="margin-bottom:16px; padding:12px; border:1px solid #999;">
                            <p><b>댓글번호:</b> ${commentItem.id}</p>
                            <p><b>작성자:</b> ${commentItem.writer}</p>
                            <p><b>내용:</b> ${commentItem.content}</p>
                            <p><b>작성일:</b> ${commentItem.created_at}</p>

                            <div style="margin-top:10px; margin-left:30px; padding:10px; border-left:3px solid #ccc;">
                                <input type="text" id="reply_writer_${commentItem.id}" placeholder="답글 작성자" style="width:180px;">
                                <input type="text" id="reply_content_${commentItem.id}" placeholder="답글 내용" style="width:320px;">
                                <button type="button" onclick="addReply(${commentItem.id})">답글 등록</button>
                            </div>
                    `;

                    if (commentItem.replies.length > 0) {
                        for (const replyItem of commentItem.replies) {
                            htmlText += `
                                <div style="margin-top:12px; margin-left:40px; padding:10px; background:#f7f7f7; border:1px solid #ddd;">
                                    <p><b>↳ 답글번호:</b> ${replyItem.id}</p>
                                    <p><b>작성자:</b> ${replyItem.writer}</p>
                                    <p><b>내용:</b> ${replyItem.content}</p>
                                    <p><b>작성일:</b> ${replyItem.created_at}</p>
                                </div>
                            `;
                        }
                    }

                    htmlText += `</div>`;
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

            async function addReply(parentId) {
                const replyWriterInput = document.getElementById("reply_writer_" + parentId);
                const replyContentInput = document.getElementById("reply_content_" + parentId);
                const messageBox = document.getElementById("messageBox");

                const replyWriterValue = replyWriterInput.value.trim();
                const replyContentValue = replyContentInput.value.trim();

                if (replyWriterValue === "" || replyContentValue === "") {
                    messageBox.innerText = "답글 작성자와 내용을 모두 입력하세요.";
                    return;
                }

                const response = await fetch("/api/replies", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        parent_id: parentId,
                        writer: replyWriterValue,
                        content: replyContentValue
                    })
                });

                const result = await response.json();

                if (result.success) {
                    messageBox.innerText = result.message;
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

    parent_sql = """
        select id, writer, content, created_at
        from comments
        where parent_id is null
        order by id desc
    """
    cursor.execute(parent_sql)
    parent_list = cursor.fetchall()

    for parent_item in parent_list:
        reply_sql = """
            select id, writer, content, created_at
            from comments
            where parent_id = %s
            order by id asc
        """
        cursor.execute(reply_sql, (parent_item["id"],))
        reply_list = cursor.fetchall()
        parent_item["replies"] = reply_list

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "comments": parent_list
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
        insert into comments (writer, content, parent_id)
        values (%s, %s, null)
    """
    cursor.execute(sql, (writer, content))

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "message": "원댓글이 등록되었습니다."
    })


@app.route("/api/replies", methods=["POST"])
def add_reply():
    request_data = request.get_json()

    if not request_data:
        return jsonify({
            "success": False,
            "message": "JSON 데이터가 없습니다."
        }), 400

    parent_id = request_data.get("parent_id")
    writer = request_data.get("writer", "").strip()
    content = request_data.get("content", "").strip()

    if not parent_id:
        return jsonify({
            "success": False,
            "message": "부모 댓글 번호가 없습니다."
        }), 400

    if writer == "" or content == "":
        return jsonify({
            "success": False,
            "message": "답글 작성자와 내용을 모두 입력하세요."
        }), 400

    conn = get_connection()
    cursor = conn.cursor()

    check_sql = """
        select id
        from comments
        where id = %s and parent_id is null
    """
    cursor.execute(check_sql, (parent_id,))
    parent_comment = cursor.fetchone()

    if parent_comment is None:
        cursor.close()
        conn.close()
        return jsonify({
            "success": False,
            "message": "부모 댓글이 존재하지 않습니다."
        }), 400

    insert_sql = """
        insert into comments (writer, content, parent_id)
        values (%s, %s, %s)
    """
    cursor.execute(insert_sql, (writer, content, parent_id))

    cursor.close()
    conn.close()

    return jsonify({
        "success": True,
        "message": "답글이 등록되었습니다."
    })


if __name__ == "__main__":
    app.run(debug=True)