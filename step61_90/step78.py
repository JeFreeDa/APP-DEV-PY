from sqlalchemy import create_engine, Column, Integer, String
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


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(100), nullable=False, unique=True)
    role = Column(String(20), nullable=False)


def get_user_by_username(username_value):
    session = SessionLocal()
    try:
        user = session.query(User).filter(User.username == username_value).first()
        return user
    finally:
        session.close()


def check_admin_permission(user):
    if user is None:
        print("존재하지 않는 사용자입니다.")
        return False

    if user.role != "admin":
        print(f"[접근 거부] {user.username} 계정은 관리자 권한이 없습니다.")
        return False

    return True


def admin_delete_image(user):
    if not check_admin_permission(user):
        return

    print(f"[관리자 기능 실행] {user.username} 님이 이미지 삭제 기능에 접근했습니다.")


def main():
    username_input = input("사용자명을 입력하세요: ").strip()

    user = get_user_by_username(username_input)

    if user is None:
        print("사용자를 찾을 수 없습니다.")
        return

    print(f"로그인 사용자: {user.username} / role: {user.role}")

    admin_delete_image(user)


if __name__ == "__main__":
    main()