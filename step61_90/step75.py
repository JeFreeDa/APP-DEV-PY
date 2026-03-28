from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# DB 접속 정보
DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "python200_db"

# SQLAlchemy 엔진 생성
# pool_size: 기본 유지 연결 수
# max_overflow: 추가로 허용할 임시 연결 수
# pool_recycle: 일정 시간이 지나면 연결을 새로 갱신
# pool_pre_ping: 죽은 연결인지 미리 확인
engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    echo=False,
    pool_size=5,
    max_overflow=10,
    pool_recycle=3600,
    pool_pre_ping=True
)

# 세션 공장 생성
SessionLocal = sessionmaker(bind=engine)

def show_recent_data():
    session = SessionLocal()
    try:
        sql = text("""
            SELECT id, year, month, clr_value
            FROM clr_history
            ORDER BY year DESC, month DESC
            LIMIT 5
        """)
        rows = session.execute(sql).fetchall()

        print("최근 CLR 데이터 5건")
        print("-" * 50)
        for row in rows:
            print(
                f"id={row.id}, year={row.year}, month={row.month}, clr_value={row.clr_value}"
            )

    except Exception as e:
        print("조회 중 오류 발생:", e)

    finally:
        session.close()  # 연결 종료가 아니라 풀에 반납됨

def test_pool_reuse():
    print("=== Connection Pool 재사용 테스트 시작 ===")

    for count in range(1, 6):
        print(f"\n[{count}번째 요청]")
        show_recent_data()

    print("\n=== 테스트 종료 ===")

if __name__ == "__main__":
    test_pool_reuse()