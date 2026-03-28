from datetime import datetime
from typing import List

from fastapi import FastAPI, Depends
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, Integer, DateTime, Text
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base,
    Session,
    Mapped,
    mapped_column,
)

DATABASE_URL = "sqlite:///./step130.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

app = FastAPI(title="Step130 Batch Processing API")


# -------------------------
# Entity
# -------------------------
class PatentDesign(Base):
    __tablename__ = "patent_designs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(20), default="DRAFT")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


# -------------------------
# DTO
# -------------------------
class PatentCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str = Field(..., min_length=5)
    category: str = Field(..., min_length=1, max_length=50)


class PatentResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class BatchUpdateResponse(BaseModel):
    before_status: str
    after_status: str
    updated_count: int


# -------------------------
# DB Dependency
# -------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# Batch Logic
# -------------------------
def run_status_batch(
    db: Session,
    before_status: str,
    after_status: str
) -> int:
    target_patents = (
        db.query(PatentDesign)
        .filter(PatentDesign.status == before_status)
        .all()
    )

    for patent in target_patents:
        patent.status = after_status

    db.commit()
    return len(target_patents)


# -------------------------
# API
# -------------------------
@app.get("/")
def home():
    return {
        "message": "130단계 - 배치 작업 기초",
        "batch_api": "/batch/patents/status"
    }


@app.post("/patents", response_model=PatentResponse)
def create_patent(
    request_data: PatentCreateRequest,
    db: Session = Depends(get_db)
):
    patent = PatentDesign(
        title=request_data.title,
        description=request_data.description,
        category=request_data.category,
        status="DRAFT"
    )

    db.add(patent)
    db.commit()
    db.refresh(patent)

    return patent


@app.get("/patents", response_model=List[PatentResponse])
def get_patents(db: Session = Depends(get_db)):
    patents = (
        db.query(PatentDesign)
        .order_by(PatentDesign.id.desc())
        .all()
    )
    return patents


@app.post("/batch/patents/status", response_model=BatchUpdateResponse)
def batch_update_patent_status(
    before_status: str,
    after_status: str,
    db: Session = Depends(get_db)
):
    updated_count_value = run_status_batch(
        db=db,
        before_status=before_status,
        after_status=after_status
    )

    return BatchUpdateResponse(
        before_status=before_status,
        after_status=after_status,
        updated_count=updated_count_value
    )