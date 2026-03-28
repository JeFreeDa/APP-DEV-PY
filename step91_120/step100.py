from flask import Flask, request, redirect
from sqlalchemy import create_engine, text
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():

    sql = text("""
        SELECT
            p.id,
            p.title,
            p.content,
            p.original_filename,
            p.created_at,
            COALESCE(SUM(CASE WHEN r.reaction_type='LIKE' THEN 1 ELSE 0 END),0) AS like_count,
            COALESCE(SUM(CASE WHEN r.reaction_type='DISLIKE' THEN 1 ELSE 0 END),0) AS dislike_count
        FROM board_posts p
        LEFT JOIN board_reactions r
            ON p.id = r.post_id
        GROUP BY p.id
        ORDER BY p.id DESC
    """)

    with engine.connect() as conn:
        rows = conn.execute(sql).mappings().all()

    row_html = ""

    for row in rows:

        file_text = row["original_filename"] or "-"

        row_html += f"""
        <tr>
            <td>{row["id"]}</td>
            <td>{row["title"]}</td>
            <td>{row["content"]}</td>
            <td>{file_text}</td>
            <td>{row["like_count"]}</td>
            <td>{row["dislike_count"]}</td>
            <td>
                <form method="post" action="/react">
                    <input type="hidden" name="post_id" value="{row["id"]}">
                    <input type="hidden" name="username" value="billionaire">
                    <input type="hidden" name="reaction_type" value="LIKE">
                    <button>추천</button>
                </form>
                <form method="post" action="/react">
                    <input type="hidden" name="post_id" value="{row["id"]}">
                    <input type="hidden" name="username" value="billionaire">
                    <input type="hidden" name="reaction_type" value="DISLIKE">
                    <button>비추천</button>
                </form>
            </td>
            <td>{row["created_at"]}</td>
        </tr>
        """

    return f"""
    <h1>100단계 - 시즌1 완성 게시판</h1>

    <form method="post" action="/write" enctype="multipart/form-data">
        <p><input name="title" placeholder="제목"></p>
        <p><textarea name="content" placeholder="내용"></textarea></p>
        <p><input type="file" name="file"></p>
        <p><button>등록</button></p>
    </form>

    <hr>

    <table border="1">
    <tr>
        <th>ID</th>
        <th>제목</th>
        <th>내용</th>
        <th>첨부</th>
        <th>추천</th>
        <th>비추천</th>
        <th>반응</th>
        <th>작성일</th>
    </tr>
    {row_html}
    </table>
    """


@app.route("/write", methods=["POST"])
def write():

    title = request.form.get("title")
    content = request.form.get("content")
    file = request.files.get("file")

    original = None
    saved = None

    if file and file.filename:
        original = file.filename
        safe = secure_filename(original)
        saved = str(uuid.uuid4()) + "_" + safe
        file.save(os.path.join(UPLOAD_FOLDER, saved))

    sql = text("""
        INSERT INTO board_posts
        (title, content, original_filename, saved_filename)
        VALUES
        (:title, :content, :original, :saved)
    """)

    with engine.begin() as conn:
        conn.execute(sql, {
            "title": title,
            "content": content,
            "original": original,
            "saved": saved
        })

    return redirect("/")


@app.route("/react", methods=["POST"])
def react():

    post_id = request.form.get("post_id")
    username = request.form.get("username")
    reaction = request.form.get("reaction_type")

    sql = text("""
        INSERT IGNORE INTO board_reactions
        (post_id, username, reaction_type)
        VALUES
        (:post_id, :username, :reaction)
    """)

    with engine.begin() as conn:
        conn.execute(sql, {
            "post_id": post_id,
            "username": username,
            "reaction": reaction
        })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)