from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# MySQL 연결 정보
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:mysql@localhost/python200_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# ORM 모델 설계
class OrmUser(db.Model):
    __tablename__ = "orm_users"

    id = db.Column(db.Integer, primary_key=True)
    login_id = db.Column(db.String(50), nullable=False, unique=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    age = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return f"<OrmUser id={self.id}, login_id={self.login_id}, name={self.name}>"


with app.app_context():
    db.create_all()
    print("orm_users 테이블 생성 완료")