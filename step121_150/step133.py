from fastapi import FastAPI
from sqlalchemy import create_engine, text
from datetime import datetime
import threading
import time

app = FastAPI()

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)


def create_table():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS scheduler_logs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            message VARCHAR(255),
            created_at DATETIME
        )
        """))
        conn.commit()


def scheduled_job():
    while True:
        now_time = datetime.now()

        with engine.connect() as conn:
            conn.execute(text("""
                INSERT INTO scheduler_logs(message, created_at)
                VALUES(:message, :created_at)
            """), {
                "message": "주기 작업 실행",
                "created_at": now_time
            })
            conn.commit()

        print("스케줄 작업 실행:", now_time)

        time.sleep(30)   # 30초마다 실행


@app.on_event("startup")
def startup():
    create_table()
    thread = threading.Thread(target=scheduled_job, daemon=True)
    thread.start()


@app.get("/")
def home():
    return {"message": "133단계 스케줄러 실행 중"}


@app.get("/logs")
def get_logs():
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT * FROM scheduler_logs
            ORDER BY created_at DESC
            LIMIT 20
        """))
        return [dict(row._mapping) for row in result]