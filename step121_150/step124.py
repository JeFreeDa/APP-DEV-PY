from datetime import datetime

from fastapi import Depends, FastAPI, Query
from pydantic import BaseModel
from sqlalchemy import DateTime, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, sessionmaker


# =========================
# DB 설정
# =========================
DB_USER = "root"
DB_PASSWORD = "mysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "python200_db"

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# =========================
# ORM Base / Entity
# =========================
class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )


# =========================
# DTO
# =========================
class ProductSuggestionResponse(BaseModel):
    id: int
    name: str
    price: int
    stock: int

    model_config = {"from_attributes": True}


class AutoCompleteResponse(BaseModel):
    keyword: str
    count: int
    items: list[ProductSuggestionResponse]


# =========================
# DB 의존성
# =========================
def get_db():
    database_session = SessionLocal()
    try:
        yield database_session
    finally:
        database_session.close()


# =========================
# Repository
# =========================
class ProductRepository:
    def find_suggestions(self, db: Session, keyword: str) -> list[Product]:
        query = (
            select(Product)
            .where(Product.name.like(f"%{keyword}%"))
            .order_by(Product.name.asc())
            .limit(10)
        )
        return db.execute(query).scalars().all()


# =========================
# Service
# =========================
class ProductService:
    def __init__(self):
        self.product_repository = ProductRepository()

    def get_suggestions(self, db: Session, keyword: str) -> AutoCompleteResponse:
        clean_keyword = keyword.strip()

        if clean_keyword == "":
            return AutoCompleteResponse(
                keyword="",
                count=0,
                items=[],
            )

        product_rows = self.product_repository.find_suggestions(db, clean_keyword)

        return AutoCompleteResponse(
            keyword=clean_keyword,
            count=len(product_rows),
            items=[
                ProductSuggestionResponse.model_validate(row)
                for row in product_rows
            ],
        )


# =========================
# FastAPI 앱
# =========================
app = FastAPI(title="124단계 - 실시간 검색 자동완성")
product_service = ProductService()


@app.get("/")
def home():
    return {
        "message": "124단계 - 자동완성 API",
        "api": "/products/autocomplete?keyword=마",
    }


@app.get("/products/autocomplete", response_model=AutoCompleteResponse)
def autocomplete_products(
    keyword: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    return product_service.get_suggestions(db, keyword)