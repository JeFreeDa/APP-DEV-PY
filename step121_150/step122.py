from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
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


class Todo(Base):
    __tablename__ = "todos_tx"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )


class TodoLog(Base):
    __tablename__ = "todo_logs_tx"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    message: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )


# =========================
# DTO
# =========================
class TodoCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    force_error: bool = False


class TodoResponse(BaseModel):
    id: int
    title: str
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
class TodoRepository:
    def save_todo(self, db: Session, todo_entity: Todo) -> None:
        db.add(todo_entity)

    def save_log(self, db: Session, log_entity: TodoLog) -> None:
        db.add(log_entity)

    def find_all_todos(self, db: Session) -> list[Todo]:
        query = select(Todo).order_by(Todo.id.asc())
        return db.execute(query).scalars().all()


# =========================
# Service
# =========================
class TodoService:
    def __init__(self):
        self.todo_repository = TodoRepository()

    def create_todo_with_transaction(
        self, db: Session, request_data: TodoCreateRequest
    ) -> Todo:
        try:
            todo_entity = Todo(title=request_data.title.strip())
            self.todo_repository.save_todo(db, todo_entity)

            log_entity = TodoLog(message=f"할 일 생성: {request_data.title.strip()}")
            self.todo_repository.save_log(db, log_entity)

            if request_data.force_error:
                raise ValueError("강제 예외 발생")

            db.commit()
            db.refresh(todo_entity)

            return todo_entity

        except Exception:
            db.rollback()
            raise HTTPException(
                status_code=500,
                detail="트랜잭션 실패: 저장이 모두 취소되었습니다.",
            )

    def get_todos(self, db: Session) -> list[Todo]:
        return self.todo_repository.find_all_todos(db)


# =========================
# FastAPI 앱
# =========================
app = FastAPI(title="122단계 - 트랜잭션 자동화")
todo_service = TodoService()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "122단계 - 세션 단위 commit / rollback",
        "create": "POST /todos",
        "list": "GET /todos",
    }


@app.post("/todos", response_model=TodoResponse)
def create_todo(
    request_data: TodoCreateRequest,
    db: Session = Depends(get_db),
):
    return todo_service.create_todo_with_transaction(db, request_data)


@app.get("/todos", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db)):
    return todo_service.get_todos(db)