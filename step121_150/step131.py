from fastapi import FastAPI
from sqlalchemy import create_engine, text
from datetime import datetime
import requests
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
        CREATE TABLE IF NOT EXISTS population_stats (
            id INT AUTO_INCREMENT PRIMARY KEY,
            region VARCHAR(100),
            population INT,
            collected_at DATETIME
        )
        """))
        conn.commit()


def collect_population():
    # 실제 API 대신 테스트용 더미 데이터
    data = [
        {"region": "Seoul", "population": 9400000},
        {"region": "Busan", "population": 3300000},
        {"region": "Daegu", "population": 2400000},
    ]

    with engine.connect() as conn:
        for item in data:
            conn.execute(text("""
                INSERT INTO population_stats(region, population, collected_at)
                VALUES(:region, :population, :collected_at)
            """), {
                "region": item["region"],
                "population": item["population"],
                "collected_at": datetime.now()
            })
        conn.commit()


def scheduler_loop():
    while True:
        collect_population()
        print("인구 통계 수집 완료:", datetime.now())
        time.sleep(60)  # 60초마다 실행


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return {"message": "131단계 인구 통계 자동 수집기 실행 중"}


@app.get("/stats")
def stats():
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT * FROM population_stats
            ORDER BY collected_at DESC
            LIMIT 20
        """))
        return [dict(row._mapping) for row in result]