from sqlalchemy import create_engine, Column, Integer, String, DateTime, text
from sqlalchemy.orm import declarative_base, sessionmaker

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "python200_db"

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    echo=False,
    pool_size=5,
    max_overflow=10,
    pool_recycle=3600,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), nullable=False)
    action = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=text("CURRENT_TIMESTAMP"))


def write_log(username_value, action_value):
    session = SessionLocal()
    try:
        log = ActivityLog(
            username=username_value,
            action=action_value
        )
        session.add(log)
        session.commit()
        print("로그 저장 완료")

    except Exception as e:
        session.rollback()
        print("로그 저장 중 오류:", e)

    finally:
        session.close()


def show_logs():
    session = SessionLocal()
    try:
        rows = session.query(ActivityLog).order_by(ActivityLog.id.desc()).all()

        print("\n=== 활동 로그 목록 ===")
        for row in rows:
            print(
                f"id={row.id}, "
                f"username={row.username}, "
                f"action={row.action}, "
                f"created_at={row.created_at}"
            )

    except Exception as e:
        print("로그 조회 중 오류:", e)

    finally:
        session.close()


def run_admin_feature(username_value):
    print(f"{username_value} 님이 관리자 기능을 실행했습니다.")
    write_log(username_value, "관리자 기능 실행")


def main():
    username_input = input("사용자명을 입력하세요: ").strip()

    if username_input == "":
        print("사용자명은 비어 있을 수 없습니다.")
        return

    run_admin_feature(username_input)
    show_logs()


if __name__ == "__main__":
    main()