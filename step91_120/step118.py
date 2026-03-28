from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import Boolean, DateTime, Integer, String, create_engine, select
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
# ORM Base
# =========================
class Base(DeclarativeBase):
    pass


# =========================
# ORM Entity
# =========================
class Todo(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    is_done: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.now
    )


# =========================
# Pydantic DTO
# =========================
class TodoCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)


class TodoResponse(BaseModel):
    id: int
    title: str
    is_done: bool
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
# FastAPI 앱
# =========================
app = FastAPI(title="118단계 - FastAPI Todo App")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "118단계 - FastAPI 기반 할 일 앱",
        "endpoints": {
            "create": "POST /todos",
            "list": "GET /todos",
            "done": "PATCH /todos/{todo_id}/done",
            "delete": "DELETE /todos/{todo_id}",
        },
    }


@app.post("/todos", response_model=TodoResponse)
def create_todo(
    request_data: TodoCreateRequest,
    db: Session = Depends(get_db),
):
    todo_entity = Todo(title=request_data.title.strip())

    db.add(todo_entity)
    db.commit()
    db.refresh(todo_entity)

    return todo_entity


@app.get("/todos", response_model=list[TodoResponse])
def get_todos(db: Session = Depends(get_db)):
    query = select(Todo).order_by(Todo.id.asc())
    todo_list = db.execute(query).scalars().all()
    return todo_list


@app.patch("/todos/{todo_id}/done", response_model=TodoResponse)
def complete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo_entity = db.get(Todo, todo_id)

    if not todo_entity:
        raise HTTPException(status_code=404, detail="해당 할 일을 찾을 수 없습니다.")

    todo_entity.is_done = True
    db.commit()
    db.refresh(todo_entity)

    return todo_entity


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo_entity = db.get(Todo, todo_id)

    if not todo_entity:
        raise HTTPException(status_code=404, detail="해당 할 일을 찾을 수 없습니다.")

    db.delete(todo_entity)
    db.commit()

    return {"message": "삭제 완료", "deleted_id": todo_id}