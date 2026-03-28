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

UPLOAD_FOLDER_PATH = "uploads"
os.makedirs(UPLOAD_FOLDER_PATH, exist_ok=True)


@app.route("/")
def home():
    select_sql = text("""
        SELECT
            id,
            title,
            content,
            original_filename,
            saved_filename,
            created_at
        FROM board_posts
        ORDER BY id DESC
    """)

    with engine.connect() as connection:
        post_rows = connection.execute(select_sql).mappings().all()

    row_html = ""
    for post_row in post_rows:
        attached_file_text = post_row["original_filename"] or "-"

        row_html += f"""
        <tr>
            <td>{post_row["id"]}</td>
            <td>{post_row["title"]}</td>
            <td>{post_row["content"]}</td>
            <td>{attached_file_text}</td>
            <td>{post_row["created_at"]}</td>
        </tr>
        """

    return f"""
    <h1>97단계 - 파일 첨부 게시판</h1>

    <form method="post" action="/write" enctype="multipart/form-data">
        <p><input type="text" name="title" placeholder="제목"></p>
        <p><textarea name="content" placeholder="내용"></textarea></p>
        <p><input type="file" name="attached_file"></p>
        <p><button type="submit">글 등록</button></p>
    </form>

    <hr>

    <table border="1" cellpadding="8">
        <tr>
            <th>ID</th>
            <th>제목</th>
            <th>내용</th>
            <th>첨부파일</th>
            <th>작성일</th>
        </tr>
        {row_html}
    </table>
    """


@app.route("/write", methods=["POST"])
def write_post():
    title_value = request.form.get("title", "").strip()
    content_value = request.form.get("content", "").strip()
    uploaded_file = request.files.get("attached_file")

    original_filename_value = None
    saved_filename_value = None

    if uploaded_file and uploaded_file.filename:
        safe_filename_value = secure_filename(uploaded_file.filename)
        unique_prefix_value = str(uuid.uuid4())
        saved_filename_value = f"{unique_prefix_value}_{safe_filename_value}"
        save_path_value = os.path.join(UPLOAD_FOLDER_PATH, saved_filename_value)

        uploaded_file.save(save_path_value)

        original_filename_value = uploaded_file.filename

    insert_sql = text("""
        INSERT INTO board_posts (
            title,
            content,
            original_filename,
            saved_filename
        ) VALUES (
            :title,
            :content,
            :original_filename,
            :saved_filename
        )
    """)

    with engine.begin() as connection:
        connection.execute(insert_sql, {
            "title": title_value,
            "content": content_value,
            "original_filename": original_filename_value,
            "saved_filename": saved_filename_value
        })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)