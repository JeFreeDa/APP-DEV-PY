from datetime import datetime

from fastapi import Depends, FastAPI, Query
from pydantic import BaseModel
from sqlalchemy import Float, Integer, create_engine, func, select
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


class ClrHistory(Base):
    __tablename__ = "clr_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    month: Mapped[int] = mapped_column(Integer, nullable=False)
    clr_value: Mapped[float] = mapped_column(Float, nullable=False)


# =========================
# DTO
# =========================
class ClrRowResponse(BaseModel):
    id: int
    year: int
    month: int
    clr_value: float

    model_config = {"from_attributes": True}


class ClrDashboardResponse(BaseModel):
    total_count: int
    average_clr: float | None
    max_clr: float | None
    min_clr: float | None
    latest_year: int | None
    latest_month: int | None
    items: list[ClrRowResponse]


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
class ClrRepository:
    def find_all(self, db: Session) -> list[ClrHistory]:
        query = select(ClrHistory).order_by(ClrHistory.year.asc(), ClrHistory.month.asc())
        return db.execute(query).scalars().all()

    def find_by_year(self, db: Session, year: int) -> list[ClrHistory]:
        query = (
            select(ClrHistory)
            .where(ClrHistory.year == year)
            .order_by(ClrHistory.month.asc())
        )
        return db.execute(query).scalars().all()

    def get_summary(self, db: Session, year: int | None = None):
        query = select(
            func.count(ClrHistory.id),
            func.avg(ClrHistory.clr_value),
            func.max(ClrHistory.clr_value),
            func.min(ClrHistory.clr_value),
        )

        if year is not None:
            query = query.where(ClrHistory.year == year)

        return db.execute(query).one()

    def get_latest_point(self, db: Session, year: int | None = None) -> ClrHistory | None:
        query = select(ClrHistory)

        if year is not None:
            query = query.where(ClrHistory.year == year)

        query = query.order_by(ClrHistory.year.desc(), ClrHistory.month.desc())
        return db.execute(query).scalars().first()


# =========================
# Service
# =========================
class ClrService:
    def __init__(self):
        self.clr_repository = ClrRepository()

    def get_dashboard(self, db: Session, year: int | None = None) -> ClrDashboardResponse:
        if year is None:
            clr_rows = self.clr_repository.find_all(db)
        else:
            clr_rows = self.clr_repository.find_by_year(db, year)

        count_value, avg_value, max_value, min_value = self.clr_repository.get_summary(db, year)
        latest_point = self.clr_repository.get_latest_point(db, year)

        return ClrDashboardResponse(
            total_count=count_value,
            average_clr=float(avg_value) if avg_value is not None else None,
            max_clr=float(max_value) if max_value is not None else None,
            min_clr=float(min_value) if min_value is not None else None,
            latest_year=latest_point.year if latest_point else None,
            latest_month=latest_point.month if latest_point else None,
            items=[ClrRowResponse.model_validate(row) for row in clr_rows],
        )


# =========================
# FastAPI 앱
# =========================
app = FastAPI(title="123단계 - CLR 대시보드 ORM 연동")
clr_service = ClrService()


@app.get("/")
def home():
    return {
        "message": "123단계 - CLR Dashboard",
        "dashboard_api": "GET /clr/dashboard",
        "year_filter_example": "/clr/dashboard?year=2025",
    }


@app.get("/clr/dashboard", response_model=ClrDashboardResponse)
def get_clr_dashboard(
    year: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return clr_service.get_dashboard(db, year)