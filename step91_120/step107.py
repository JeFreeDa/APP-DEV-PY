from sqlalchemy import create_engine, Integer, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    login_id: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    username: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False)

    def __repr__(self):
        return (
            f"User(id={self.id}, login_id='{self.login_id}', "
            f"username='{self.username}', email='{self.email}')"
        )


engine = create_engine("sqlite:///step107.db", echo=False)

Base.metadata.create_all(engine)


with Session(engine) as session:
    exists_stmt = select(User).where(User.login_id == "billionaire")
    exists_user = session.scalar(exists_stmt)

    if exists_user is None:
        new_user = User(
            login_id="billionaire",
            username="억만장자님",
            email="billionaire@example.com"
        )
        session.add(new_user)
        session.commit()


with Session(engine) as session:
    stmt = select(User)
    users = session.scalars(stmt).all()

    for user_entity in users:
        print(user_entity)