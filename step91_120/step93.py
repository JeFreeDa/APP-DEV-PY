from flask import Flask, Response
from sqlalchemy import create_engine, text
import csv
import io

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
    return """
    <h1>93단계 - CSV 파일 내보내기</h1>
    <p><a href="/export/users.csv">회원 데이터 CSV 다운로드</a></p>
    """


@app.route("/export/users.csv")
def export_users_csv():
    sql = text("""
        SELECT
            id,
            username,
            role,
            failed_count,
            is_locked
        FROM users
        ORDER BY id ASC
    """)

    with engine.connect() as connection:
        rows = connection.execute(sql).mappings().all()

    output_buffer = io.StringIO()
    csv_writer = csv.writer(output_buffer)

    csv_writer.writerow([
        "id",
        "username",
        "role",
        "failed_count",
        "is_locked"
    ])

    for row in rows:
        csv_writer.writerow([
            row["id"],
            row["username"],
            row["role"],
            row["failed_count"],
            row["is_locked"]
        ])

    csv_text = output_buffer.getvalue()
    csv_bytes = csv_text.encode("utf-8-sig")

    return Response(
        csv_bytes,
        mimetype="text/csv; charset=utf-8",
        headers={
            "Content-Disposition": "attachment; filename=users_export.csv"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)