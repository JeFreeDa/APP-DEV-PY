from fastapi import FastAPI, APIRouter

app = FastAPI()
router = APIRouter()


class UserService:
    def get_users(self):
        return ["홍길동", "이순신", "강감찬"]


user_service = UserService()


@router.get("/users")
def get_users():
    return user_service.get_users()


app.include_router(router)