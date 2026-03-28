from flask import Flask, request, redirect
from sqlalchemy import create_engine, text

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


@app.route("/")
def home():
    post_sql = text("""
        SELECT
            p.id,
            p.title,
            p.content,
            p.created_at,
            COALESCE(SUM(CASE WHEN r.reaction_type = 'LIKE' THEN 1 ELSE 0 END), 0) AS like_count,
            COALESCE(SUM(CASE WHEN r.reaction_type = 'DISLIKE' THEN 1 ELSE 0 END), 0) AS dislike_count
        FROM board_posts p
        LEFT JOIN board_reactions r
            ON p.id = r.post_id
        GROUP BY p.id, p.title, p.content, p.created_at
        ORDER BY p.id DESC
    """)

    with engine.connect() as connection:
        post_rows = connection.execute(post_sql).mappings().all()

    row_html = ""
    for post_row in post_rows:
        row_html += f"""
        <tr>
            <td>{post_row["id"]}</td>
            <td>{post_row["title"]}</td>
            <td>{post_row["content"]}</td>
            <td>{post_row["like_count"]}</td>
            <td>{post_row["dislike_count"]}</td>
            <td>
                <form method="post" action="/react" style="display:inline;">
                    <input type="hidden" name="post_id" value="{post_row["id"]}">
                    <input type="hidden" name="username" value="billionaire">
                    <input type="hidden" name="reaction_type" value="LIKE">
                    <button type="submit">추천</button>
                </form>

                <form method="post" action="/react" style="display:inline;">
                    <input type="hidden" name="post_id" value="{post_row["id"]}">
                    <input type="hidden" name="username" value="billionaire">
                    <input type="hidden" name="reaction_type" value="DISLIKE">
                    <button type="submit">비추천</button>
                </form>
            </td>
            <td>{post_row["created_at"]}</td>
        </tr>
        """

    return f"""
    <h1>98단계 - 추천/비추천 중복 방지</h1>

    <table border="1" cellpadding="8">
        <tr>
            <th>ID</th>
            <th>제목</th>
            <th>내용</th>
            <th>추천 수</th>
            <th>비추천 수</th>
            <th>반응</th>
            <th>작성일</th>
        </tr>
        {row_html}
    </table>
    """


@app.route("/react", methods=["POST"])
def react_post():
    post_id_value = request.form.get("post_id", "").strip()
    username_value = request.form.get("username", "").strip()
    reaction_type_value = request.form.get("reaction_type", "").strip()

    if reaction_type_value not in ["LIKE", "DISLIKE"]:
        return "잘못된 반응 타입입니다."

    check_sql = text("""
        SELECT id
        FROM board_reactions
        WHERE post_id = :post_id
          AND username = :username
          AND reaction_type = :reaction_type
    """)

    insert_sql = text("""
        INSERT INTO board_reactions (
            post_id,
            username,
            reaction_type
        ) VALUES (
            :post_id,
            :username,
            :reaction_type
        )
    """)

    with engine.begin() as connection:
        existed_row = connection.execute(check_sql, {
            "post_id": post_id_value,
            "username": username_value,
            "reaction_type": reaction_type_value
        }).fetchone()

        if existed_row is None:
            connection.execute(insert_sql, {
                "post_id": post_id_value,
                "username": username_value,
                "reaction_type": reaction_type_value
            })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)