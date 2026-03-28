from fastapi import FastAPI
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta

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

# 메모리 캐시
population_cache = {
    "data": None,
    "expires_at": None
}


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


def insert_sample_data():
    with engine.connect() as conn:
        count_result = conn.execute(text("SELECT COUNT(*) AS cnt FROM population_stats"))
        row = count_result.fetchone()

        if row and row._mapping["cnt"] == 0:
            now_time = datetime.now()

            sample_rows = [
                {"region": "Seoul", "population": 9400000, "collected_at": now_time},
                {"region": "Busan", "population": 3300000, "collected_at": now_time},
                {"region": "Daegu", "population": 2400000, "collected_at": now_time},
            ]

            for item in sample_rows:
                conn.execute(text("""
                    INSERT INTO population_stats(region, population, collected_at)
                    VALUES(:region, :population, :collected_at)
                """), item)

            conn.commit()


def load_population_from_db():
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT id, region, population, collected_at
            FROM population_stats
            ORDER BY collected_at DESC, id DESC
            LIMIT 20
        """))
        return [dict(row._mapping) for row in result]


@app.on_event("startup")
def startup():
    create_table()
    insert_sample_data()


@app.get("/")
def home():
    return {"message": "132단계 캐시 활용 앱 실행 중"}


@app.get("/stats")
def stats():
    now_time = datetime.now()

    if (
        population_cache["data"] is not None
        and population_cache["expires_at"] is not None
        and now_time < population_cache["expires_at"]
    ):
        return {
            "source": "cache",
            "cached_until": population_cache["expires_at"],
            "items": population_cache["data"]
        }

    db_rows = load_population_from_db()

    population_cache["data"] = db_rows
    population_cache["expires_at"] = now_time + timedelta(seconds=30)

    return {
        "source": "database",
        "cached_until": population_cache["expires_at"],
        "items": db_rows
    }


@app.post("/cache/clear")
def clear_cache():
    population_cache["data"] = None
    population_cache["expires_at"] = None

    return {"message": "캐시 비우기 완료"}