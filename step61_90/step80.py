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


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    price = Column(Integer, nullable=False)
    stock = Column(Integer, nullable=False)
    created_at = Column(DateTime, server_default=text("CURRENT_TIMESTAMP"))


def show_product_list():
    session = SessionLocal()
    try:
        product_list = session.query(Product).order_by(Product.id.asc()).all()

        print("\n=== 상품 리스트 ===")
        for product in product_list:
            print(
                f"상품번호: {product.id} | "
                f"상품명: {product.name} | "
                f"가격: {product.price}원 | "
                f"재고: {product.stock}개"
            )

    except Exception as e:
        print("상품 조회 중 오류:", e)

    finally:
        session.close()


def main():
    show_product_list()


if __name__ == "__main__":
    main()