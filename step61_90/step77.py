from sqlalchemy import create_engine, Column, Integer, String, DateTime, text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import os
import shutil

DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "python200_db"

UPLOAD_DIR = "uploads"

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


class ImageGallery(Base):
    __tablename__ = "image_gallery"

    id = Column(Integer, primary_key=True, autoincrement=True)
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    created_at = Column(DateTime, server_default=text("CURRENT_TIMESTAMP"))


def create_upload_dir():
    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)


def save_file_and_db(source_path):
    if not os.path.exists(source_path):
        print("파일이 존재하지 않습니다.")
        return

    filename = os.path.basename(source_path)
    name, ext = os.path.splitext(filename)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    new_filename = f"{name}_{timestamp}{ext}"
    saved_path = os.path.join(UPLOAD_DIR, new_filename)

    shutil.copy(source_path, saved_path)

    session = SessionLocal()
    try:
        image = ImageGallery(
            file_name=new_filename,
            file_path=saved_path
        )
        session.add(image)
        session.commit()
        print("파일 저장 + DB 등록 완료")

    except Exception as e:
        session.rollback()
        print("DB 저장 중 오류:", e)

    finally:
        session.close()


def show_gallery():
    session = SessionLocal()
    try:
        rows = session.query(ImageGallery).order_by(ImageGallery.id.desc()).all()

        print("\n=== 이미지 갤러리 목록 ===")
        for row in rows:
            print(
                f"id={row.id}, "
                f"file_name={row.file_name}, "
                f"file_path={row.file_path}, "
                f"created_at={row.created_at}"
            )

    except Exception as e:
        print("조회 중 오류:", e)

    finally:
        session.close()


def main():
    create_upload_dir()

    # 테스트용 이미지 파일
    test_file = "jwy.jpg"

    save_file_and_db(test_file)
    show_gallery()


if __name__ == "__main__":
    main()