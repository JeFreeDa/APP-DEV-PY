from datetime import datetime
from typing import List

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import (
    sessionmaker,
    declarative_base,
    Session,
    Mapped,
    mapped_column,
    relationship,
)

DATABASE_URL = "sqlite:///./step129.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

app = FastAPI(title="Step129 Patent Version History API")


# -------------------------
# Entity
# -------------------------
class PatentDesign(Base):
    __tablename__ = "patent_designs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50))
    current_version: Mapped[int] = mapped_column(Integer, default=1)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    histories: Mapped[List["PatentDesignHistory"]] = relationship(
        back_populates="patent",
        cascade="all, delete-orphan",
        order_by="PatentDesignHistory.version_no.desc()"
    )


class PatentDesignHistory(Base):
    __tablename__ = "patent_design_histories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    patent_id: Mapped[int] = mapped_column(ForeignKey("patent_designs.id"))
    version_no: Mapped[int] = mapped_column(Integer)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50))
    saved_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    patent: Mapped["PatentDesign"] = relationship(back_populates="histories")


# -------------------------
# DTO
# -------------------------
class PatentCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str = Field(..., min_length=5)
    category: str = Field(..., min_length=1, max_length=50)


class PatentUpdateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str = Field(..., min_length=5)
    category: str = Field(..., min_length=1, max_length=50)


class PatentResponse(BaseModel):
    id: int
    title: str
    description: str
    category: str
    current_version: int
    created_at: datetime

    class Config:
        from_attributes = True


class PatentHistoryResponse(BaseModel):
    id: int
    patent_id: int
    version_no: int
    title: str
    description: str
    category: str
    saved_at: datetime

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
    return {
        "message": "129단계 - 특허 디자인 버전 히스토리 관리 API"
    }


@app.post("/patents", response_model=PatentResponse)
def create_patent(request_data: PatentCreateRequest, db: Session = Depends(get_db)):
    patent = PatentDesign(
        title=request_data.title,
        description=request_data.description,
        category=request_data.category,
        current_version=1
    )

    db.add(patent)
    db.commit()
    db.refresh(patent)

    first_history = PatentDesignHistory(
        patent_id=patent.id,
        version_no=1,
        title=patent.title,
        description=patent.description,
        category=patent.category
    )

    db.add(first_history)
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

    if patent is None:
        raise HTTPException(status_code=404, detail="특허 디자인이 없습니다.")

    return patent


@app.put("/patents/{patent_id}", response_model=PatentResponse)
def update_patent(
    patent_id: int,
    request_data: PatentUpdateRequest,
    db: Session = Depends(get_db)
):
    patent = db.query(PatentDesign).filter(PatentDesign.id == patent_id).first()

    if patent is None:
        raise HTTPException(status_code=404, detail="특허 디자인이 없습니다.")

    next_version = patent.current_version + 1

    patent.title = request_data.title
    patent.description = request_data.description
    patent.category = request_data.category
    patent.current_version = next_version

    history = PatentDesignHistory(
        patent_id=patent.id,
        version_no=next_version,
        title=patent.title,
        description=patent.description,
        category=patent.category
    )

    db.add(history)
    db.commit()
    db.refresh(patent)

    return patent


@app.get("/patents/{patent_id}/histories", response_model=List[PatentHistoryResponse])
def get_patent_histories(patent_id: int, db: Session = Depends(get_db)):
    patent = db.query(PatentDesign).filter(PatentDesign.id == patent_id).first()

    if patent is None:
        raise HTTPException(status_code=404, detail="특허 디자인이 없습니다.")

    histories = (
        db.query(PatentDesignHistory)
        .filter(PatentDesignHistory.patent_id == patent_id)
        .order_by(PatentDesignHistory.version_no.desc())
        .all()
    )

    return histories


# -------------------------
# 테이블 생성
# -------------------------
Base.metadata.create_all(bind=engine)