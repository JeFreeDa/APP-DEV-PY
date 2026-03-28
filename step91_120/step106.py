from sqlalchemy import create_engine, String, Integer, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)


engine = create_engine("sqlite:///step106.db", echo=False)


Base.metadata.create_all(engine)


with Session(engine) as session:
    new_user = User(username="hong", age=30)
    session.add(new_user)
    session.commit()


with Session(engine) as session:
    stmt = select(User)
    users = session.scalars(stmt).all()

    for user in users:
        print(f"id={user.id}, username={user.username}, age={user.age}")