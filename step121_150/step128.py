from datetime import datetime
from typing import Optional, List

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, Integer, DateTime, Text
from sqlalchemy.orm import sessionmaker, declarative_base, Session, Mapped, mapped_column

DATABASE_URL = "sqlite:///./step128.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

app = FastAPI(title="Step128 Patent Design API")


# -------------------------
# Entity
# -------------------------
class PatentDesign(Base):
    __tablename__ = "patent_designs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


# -------------------------
# DTO
# -------------------------
class PatentCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str = Field(..., min_length=5)
    category: str = Field(...)


class PatentResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    created_at: datetime

    class Config:
        from_attributes = True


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
# API
# -------------------------
@app.get("/")
def home():
    return {"message": "128단계 특허 디자인 관리 API"}


@app.post("/patents", response_model=PatentResponse)
def create_patent(request: PatentCreateRequest, db: Session = Depends(get_db)):
    patent = PatentDesign(
        title=request.title,
        description=request.description,
        category=request.category
    )

    db.add(patent)
    db.commit()
    db.refresh(patent)

    return patent


@app.get("/patents", response_model=List[PatentResponse])
def get_patents(db: Session = Depends(get_db)):
    patents = db.query(PatentDesign).order_by(PatentDesign.id.desc()).all()
    return patents


@app.get("/patents/{patent_id}", response_model=PatentResponse)
def get_patent(patent_id: int, db: Session = Depends(get_db)):
    patent = db.query(PatentDesign).filter(PatentDesign.id == patent_id).first()

    if not patent:
        raise HTTPException(status_code=404, detail="특허 디자인 없음")

    return patent


# -------------------------
# 테이블 생성
# -------------------------
Base.metadata.create_all(bind=engine)