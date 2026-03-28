from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL 연결 정보
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:mysql@localhost/python200_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class ClrHistory(db.Model):
    __tablename__ = "clr_history"

    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    age_20_40_population = db.Column(db.Integer, nullable=False)
    total_population = db.Column(db.Integer, nullable=False)
    clr_value = db.Column(db.Numeric(10, 4), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())


with app.app_context():
    year_input = input("조회할 연도 입력 (전체 조회는 엔터): ").strip()
    month_input = input("조회할 월 입력 (전체 조회는 엔터): ").strip()

    query = ClrHistory.query

    if year_input != "":
        query = query.filter(ClrHistory.year == int(year_input))

    if month_input != "":
        query = query.filter(ClrHistory.month == int(month_input))

    rows = query.order_by(ClrHistory.year.asc(), ClrHistory.month.asc()).all()

    print("\n[조회 결과]")
    print("-" * 80)

    if len(rows) == 0:
        print("조건에 맞는 데이터가 없습니다.")
    else:
        for row in rows:
            print(
                f"{row.year}년 {row.month}월 | "
                f"20~40대 인구: {row.age_20_40_population} | "
                f"전체 인구: {row.total_population} | "
                f"CLR: {row.clr_value}"
            )

        print("-" * 80)
        print(f"조회 건수: {len(rows)}건")