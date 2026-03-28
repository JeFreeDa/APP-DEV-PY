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


def create_tables():
    with engine.connect() as conn:
        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS welfare_targets (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            income INT
        )
        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS welfare_alerts (
            id INT AUTO_INCREMENT PRIMARY KEY,
            target_id INT,
            message VARCHAR(255),
            created_at DATETIME
        )
        """))
        conn.commit()


def insert_sample():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) AS cnt FROM welfare_targets"))
        row = result.fetchone()

        if row._mapping["cnt"] == 0:
            conn.execute(text("""
                INSERT INTO welfare_targets(name, age, income)
                VALUES
                ('Kim', 67, 900000),
                ('Lee', 45, 3200000),
                ('Park', 72, 800000)
            """))
            conn.commit()


def check_welfare_condition():
    while True:
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT id, name, age, income
                FROM welfare_targets
            """))

            rows = result.fetchall()

            for row in rows:
                data = row._mapping

                # 조건: 고령 + 저소득
                if data["age"] >= 65 and data["income"] <= 1000000:
                    message = f"{data['name']} 복지 대상 조건 충족"

                    conn.execute(text("""
                        INSERT INTO welfare_alerts(target_id, message, created_at)
                        VALUES(:target_id, :message, :created_at)
                    """), {
                        "target_id": data["id"],
                        "message": message,
                        "created_at": datetime.now()
                    })

            conn.commit()

        print("복지 조건 검사 완료", datetime.now())

        time.sleep(30)


@app.on_event("startup")
def startup():
    create_tables()
    insert_sample()

    thread = threading.Thread(target=check_welfare_condition, daemon=True)
    thread.start()


@app.get("/")
def home():
    return {"message": "134단계 복지 자동 알림 실행 중"}


@app.get("/alerts")
def alerts():
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT *
            FROM welfare_alerts
            ORDER BY created_at DESC
            LIMIT 20
        """))
        return [dict(row._mapping) for row in result]