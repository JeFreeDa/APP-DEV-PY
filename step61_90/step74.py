from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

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
    try:
        row1 = ClrHistory(
            year=2030,
            month=1,
            age_20_40_population=20000000,
            total_population=50000000,
            clr_value=0.4000
        )

        row2 = ClrHistory(
            year=2030,
            month=None,   # 일부러 에러 유도
            age_20_40_population=19950000,
            total_population=49950000,
            clr_value=0.3994
        )

        db.session.add(row1)
        db.session.add(row2)
        db.session.commit()

        print("트랜잭션 성공: 데이터 저장 완료")

    except SQLAlchemyError as error:
        db.session.rollback()
        print("트랜잭션 실패: 전체 작업 취소")
        print("에러 내용:", error)