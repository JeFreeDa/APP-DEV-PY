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


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def find_all(self):
        stmt = select(User)
        return self.session.scalars(stmt).all()

    def find_by_login_id(self, login_id_value: str):
        stmt = select(User).where(User.login_id == login_id_value)
        return self.session.scalar(stmt)

    def save(self, user_entity: User):
        self.session.add(user_entity)
        self.session.commit()
        self.session.refresh(user_entity)
        return user_entity


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def create_user_if_not_exists(self, login_id_value: str, username_value: str, email_value: str):
        found_user = self.user_repository.find_by_login_id(login_id_value)

        if found_user is not None:
            return found_user

        new_user = User(
            login_id=login_id_value,
            username=username_value,
            email=email_value
        )
        return self.user_repository.save(new_user)

    def get_all_users(self):
        return self.user_repository.find_all()


engine = create_engine("sqlite:///step108.db", echo=False)
Base.metadata.create_all(engine)


with Session(engine) as session:
    user_repository = UserRepository(session)
    user_service = UserService(user_repository)

    user_service.create_user_if_not_exists(
        login_id_value="billionaire",
        username_value="억만장자님",
        email_value="billionaire@example.com"
    )

    users = user_service.get_all_users()

    for user_entity in users:
        print(user_entity)