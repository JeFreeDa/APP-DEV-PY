from datetime import datetime

from fastapi import APIRouter, Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import DateTime, Integer, String, Text, create_engine, select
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


class BoardPost(Base):
    __tablename__ = "board_posts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    writer: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )


# =========================
# DTO
# =========================
class BoardCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    writer: str = Field(..., min_length=1, max_length=100)


class BoardResponse(BaseModel):
    id: int
    title: str
    content: str
    writer: str
    created_at: datetime

    model_config = {"from_attributes": True}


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
class BoardRepository:
    def save(self, db: Session, board_post: BoardPost) -> BoardPost:
        db.add(board_post)
        db.commit()
        db.refresh(board_post)
        return board_post

    def find_all(self, db: Session) -> list[BoardPost]:
        query = select(BoardPost).order_by(BoardPost.id.desc())
        return db.execute(query).scalars().all()

    def find_by_id(self, db: Session, post_id: int) -> BoardPost | None:
        return db.get(BoardPost, post_id)


# =========================
# Service
# =========================
class BoardService:
    def __init__(self):
        self.board_repository = BoardRepository()

    def create_post(self, db: Session, request_data: BoardCreateRequest) -> BoardPost:
        board_post = BoardPost(
            title=request_data.title.strip(),
            content=request_data.content.strip(),
            writer=request_data.writer.strip(),
        )
        return self.board_repository.save(db, board_post)

    def get_posts(self, db: Session) -> list[BoardPost]:
        return self.board_repository.find_all(db)

    def get_post(self, db: Session, post_id: int) -> BoardPost:
        board_post = self.board_repository.find_by_id(db, post_id)

        if not board_post:
            raise HTTPException(status_code=404, detail="게시글을 찾을 수 없습니다.")

        return board_post


# =========================
# FastAPI 앱 / Router
# =========================
app = FastAPI(title="119단계 - 단일 파일 게시판")
router = APIRouter(prefix="/posts", tags=["Board"])
board_service = BoardService()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "119단계 - FastAPI 게시판 단일 파일 버전",
        "docs": "/docs",
    }


@router.post("", response_model=BoardResponse)
def create_post(
    request_data: BoardCreateRequest,
    db: Session = Depends(get_db),
):
    return board_service.create_post(db, request_data)


@router.get("", response_model=list[BoardResponse])
def get_posts(db: Session = Depends(get_db)):
    return board_service.get_posts(db)


@router.get("/{post_id}", response_model=BoardResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    return board_service.get_post(db, post_id)


app.include_router(router)