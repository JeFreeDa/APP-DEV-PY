from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session, Mapped, mapped_column

app = FastAPI(title="Step 115 MySQL Test DB")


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

engine = create_engine(
    DATABASE_URL,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# =========================
# Entity
# =========================
class Member(Base):
    __tablename__ = "members_115"

    member_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    age: Mapped[int] = mapped_column(Integer, nullable=False)


# =========================
# DTO
# =========================
class MemberCreateRequest(BaseModel):
    name: str
    email: str
    age: int


class MemberResponse(BaseModel):
    member_id: int
    name: str
    email: str
    age: int

    model_config = ConfigDict(from_attributes=True)


# =========================
# DB 세션
# =========================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================
# 시작 시 테이블 생성
# =========================
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


# =========================
# 홈
# =========================
@app.get("/")
def home():
    return {
        "message": "115단계 - MySQL 기반 테스트 DB 활용",
        "database": "MySQL",
        "table": "members_115",
        "endpoints": [
            "GET /members",
            "GET /members/{member_id}",
            "POST /members"
        ]
    }


# =========================
# 회원 등록
# =========================
@app.post("/members", response_model=MemberResponse, status_code=status.HTTP_201_CREATED)
def create_member(request_data: MemberCreateRequest, db: Session = Depends(get_db)):
    existing_member = (
        db.query(Member)
        .filter(Member.email == request_data.email)
        .first()
    )

    if existing_member is not None:
        raise HTTPException(status_code=400, detail="이미 존재하는 이메일입니다.")

    new_member = Member(
        name=request_data.name,
        email=request_data.email,
        age=request_data.age
    )

    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member


# =========================
# 전체 조회
# =========================
@app.get("/members", response_model=list[MemberResponse])
def get_members(db: Session = Depends(get_db)):
    member_list = (
        db.query(Member)
        .order_by(Member.member_id.asc())
        .all()
    )
    return member_list


# =========================
# 단건 조회
# =========================
@app.get("/members/{member_id}", response_model=MemberResponse)
def get_member(member_id: int, db: Session = Depends(get_db)):
    member_row = (
        db.query(Member)
        .filter(Member.member_id == member_id)
        .first()
    )

    if member_row is None:
        raise HTTPException(status_code=404, detail="회원을 찾을 수 없습니다.")

    return member_row